# 64-maze-blitz-v4

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/karmilanerila/64-maze-blitz-v4/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/karmilanerila/64-maze-blitz-v4/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fastest Python solver for batches of up to 64 grid mazes: it prints the
minimum number of 4-directional steps from S to E for each maze, or -1
when E is unreachable. Open grids are searched with a whole-grid
bit-parallel breadth-first frontier held in one Python big integer, so a
full BFS layer costs a handful of C-speed shifts and masks. Corridor
mazes (perfect, braided, serpentine), where the diameter runs to
thousands of layers but the frontier stays tiny, switch to a
bidirectional cell-by-cell search on a wall-padded flat grid with one
signed distance array. The choice is made per maze from its wall
density, measured with a C-speed byte count.

## Run it

```sh
python3 main.py < sample.txt
```

In grading the program reads the batch from /input/<id>.in and writes
one answer per line to /output/<id>.out.

---

<sub>Entered on [make.fun](https://make.fun/?ref=h379tqrk&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
