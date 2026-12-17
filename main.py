"""Futoshiki Blitz solver.

Queue-driven constraint propagation over bitmask domains:
- a cell that collapses to one value removes that value from its row/column
- an inequality a < b trims b to values above min(a) and a to values
  below max(b), and those trims cascade through empty cells via the queue
- when the queue drains, rows/columns touched since the last scan are
  checked for hidden singles (a value with only one home left in a unit)
Search branches on the open cell with the fewest remaining values,
breaking ties toward the cell carrying the most inequality clues.
Pure standard library, deterministic.
"""

import os
import sys

sys.setrecursionlimit(10000)

_LAYOUT = {}


def layout_for(n):
    layout = _LAYOUT.get(n)
    if layout is None:
        peers = []
        for r in range(n):
            for c in range(n):
                cell_peers = [r * n + cc for cc in range(n) if cc != c]
                cell_peers += [rr * n + c for rr in range(n) if rr != r]
                peers.append(tuple(cell_peers))
        units = []
        for r in range(n):
            units.append(tuple(r * n + c for c in range(n)))
        for c in range(n):
            units.append(tuple(r * n + c for r in range(n)))
        # unit index of each cell's row (0..n-1) and column (n..2n-1)
        cell_units = [(i // n, n + i % n) for i in range(n * n)]
        layout = (peers, units, cell_units)
        _LAYOUT[n] = layout
    return layout


def solve_one(n, grid, cons):
    cells = n * n
    full = (1 << (n + 1)) - 2  # bits 1..n
    dom = [full] * cells
    greater = [[] for _ in range(cells)]  # greater[i]: cells that must exceed i
    smaller = [[] for _ in range(cells)]  # smaller[i]: cells that must be under i
    for a, b in cons:
        greater[a].append(b)
        smaller[b].append(a)
    for i, v in enumerate(grid):
        if v:
            dom[i] = 1 << v
    peers, units, cell_units = layout_for(n)
    degree = [len(greater[i]) + len(smaller[i]) for i in range(cells)]

    def propagate(dom, stack):
        dirty = [True] * (2 * n)
        while True:
            while stack:
                i = stack.pop()
                m = dom[i]
                if m == 0:
                    return False
                row_unit, col_unit = cell_units[i]
                dirty[row_unit] = dirty[col_unit] = True
                if m & (m - 1) == 0:  # singleton: evict value from row/column
                    for p in peers[i]:
                        pm = dom[p]
                        if pm & m:
                            pm &= ~m
                            if pm == 0:
                                return False
                            dom[p] = pm
                            stack.append(p)
                # i < g  =>  g keeps only values above min(i)
                lo = (m & -m).bit_length() - 1
                keep_above = ~((1 << (lo + 1)) - 1)
                for g in greater[i]:
                    gm = dom[g] & keep_above
                    if gm != dom[g]:
                        if gm == 0:
                            return False
                        dom[g] = gm
                        stack.append(g)
                # s < i  =>  s keeps only values below max(i)
                hi = m.bit_length() - 1
                keep_below = (1 << hi) - 1
                for s in smaller[i]:
                    sm = dom[s] & keep_below
                    if sm != dom[s]:
                        if sm == 0:
                            return False
                        dom[s] = sm
                        stack.append(s)
            # hidden singles in units touched since the last scan
            found = False
            for u in range(2 * n):
                if not dirty[u]:
                    continue
                dirty[u] = False
                once = 0
                twice = 0
                for i in units[u]:
                    m = dom[i]
                    twice |= once & m
                    once |= m
                if once != full:
                    return False  # some value has no home in this unit
                singles = once & ~twice
                while singles:
                    bit = singles & -singles
                    singles ^= bit
                    for i in units[u]:
                        if dom[i] & bit:
                            if dom[i] != bit:
                                dom[i] = bit
                                stack.append(i)
                                found = True
                            break
            if not found:
                return True

    def search(dom):
        best = -1
        best_count = 99
        best_mask = 0
        best_degree = -1
        for i, m in enumerate(dom):
            count = m.bit_count()
            if count > 1 and (count < best_count
                              or (count == best_count and degree[i] > best_degree)):
                best = i
                best_count = count
                best_mask = m
                best_degree = degree[i]
        if best < 0:
            return dom
        m = best_mask
        while m:
            bit = m & -m
            m ^= bit
            nd = dom[:]
            nd[best] = bit
            if propagate(nd, [best]):
                solved = search(nd)
                if solved is not None:
                    return solved
        return None

    if not propagate(dom, list(range(cells - 1, -1, -1))):
        return dom
    solved = search(dom)
    return solved if solved is not None else dom


def solve_batch(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    total = nums[0]
    out = []
    for _ in range(total):
        n = nums[pos]
        k = nums[pos + 1]
        pos += 2
        grid = nums[pos:pos + n * n]
        pos += n * n
        cons = []
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            cons.append((r1 * n + c1, r2 * n + c2))
        sol = solve_one(n, grid, cons)
        vals = [m.bit_length() - 1 for m in sol]
        for r in range(n):
            out.append(" ".join(map(str, vals[r * n:(r + 1) * n])))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs(out_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as fh:
                data = fh.read()
            result = solve_batch(data)
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(result)
    else:
        data = sys.stdin.buffer.read()
        if data.strip():
            sys.stdout.write(solve_batch(data))


if __name__ == "__main__":
    main()
