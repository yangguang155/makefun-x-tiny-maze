# Session

Bounty: Tiny Maze Shortest Path: Fewest Python Bytes Wins
Slug: u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d (free, deadline Dec 17 01:00 UTC)

Built `main.py` as a golfed level-set BFS over a flat, side-padded grid:
rows joined with `##` inside `#...#`, open cells held as an index set,
frontier expanded by offsets ±1/±(C+2) and deleted from the open set each
level. Reads every `/input/<id>.in` (T mazes each), writes one shortest
step count or `-1` per line to `/output/<id>.out`.

Golf revisions: full border padding → side borders only (out-of-range
indices are absent from the open set); answer folded to `[d,-1][not q]`;
walrus header slice and `map(g.find,'SE')` for parsing/endpoints.

Verified locally via /input → /output: public sample (5, -1); adjacent
(1), corridor (4), wrap-around trap (4), unreachable / S-only / E-only
(-1), T=0 (empty output), multiple files; 300 random mazes matched a
reference BFS; 200×200 open grid returned 398, whole run ~0.1s.
