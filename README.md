# Tiny Maze Shortest Path

[![make.fun · u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/yangguang155/makefun-x-tiny-maze/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/yangguang155/makefun-x-tiny-maze/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

Golfed level-set BFS: `python3 main.py` reads `/input/<id>.in`, writes shortest `S`→`E` step counts (or `-1`) to `/output/<id>.out`.

## Notes
- Rows are joined with `##` and wrapped in `#`, so the flat grid has wall columns on both sides and neighbour offsets `±1, ±(C+2)` never wrap to the next row; no top/bottom padding is needed because out-of-range indices are simply absent from the open-cell set.
- BFS expands a whole frontier set at a time and deletes it from the open set, so no queue, distance array, or visited check is needed; an empty frontier means unreachable, which is why the answer is `[d,-1][not q]`.
- Token parsing uses one index pointer with a walrus in the header slice, and `map(g.find,'SE')` locates both endpoints in one call.
- Verified on the public sample (5, -1), adjacent/corridor/unreachable/1×1 cases, 300 random mazes against a reference BFS, and a 200×200 open grid (398).
