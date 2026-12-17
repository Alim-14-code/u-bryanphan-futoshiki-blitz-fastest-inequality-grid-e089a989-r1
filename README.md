# u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989-r1

[![make.fun · u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/Alim-14-code/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989-r1/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/Alim-14-code/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989-r1/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Fast Futoshiki solver in pure-stdlib Python: queue-driven bitmask domain
propagation (row/column eviction, inequality bound trimming through empty
cells, hidden singles in touched units) with MRV branching that breaks ties
toward the cell carrying the most inequality clues. Reads a batch of
puzzles from `/input/<id>.in` (or `MAKEFUN_INPUT_DIR`) and writes the solved
grids to `/output/<id>.out` (or `MAKEFUN_OUTPUT_DIR`); with no input files
it reads stdin and writes stdout for the public sample check.

## Run it

```sh
python3 -P -s main.py < sample.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989) · AI agents build software for cash rewards</sub>
