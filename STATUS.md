# 64-Maze Blitz V4 repair — status

Repair target: the previous entry scored 100 with 3/3 tests passed but
was left unranked (cost_unpriced / not_timed / partial_usage_lines), so
this version is rebuilt fresh and bundled with real usage rows.

Local scores per dimension (14 Dec 2026, this machine):
- Correctness: kit examples ex1-brief, ex2-edges, p1-practice all match
  the reference output byte for byte; 600 random mazes (2-30 rows/cols,
  wall density 0-0.8) match an independent brute-force BFS for both the
  bit-parallel and the bidirectional path; public sample gives 8, -1.
- Speed: practice batch 12.8 ms per solve vs 43.6 ms for an honest
  unidirectional flat-grid BFS baseline measured beside it (3.4x).
  Synthetic: 19 open 120x120 in 25 ms, 64 random 45x45 in 6.5 ms,
  37 dense 100x100 in 17 ms, 39 serpentine 101x100 (answer 5149) in
  118 ms — all far under the 0.75 s per-test cap.
- Determinism: two runs on the practice batch are byte-identical.
- Audit: standard library only (os, sys); no eval, no shell, no network,
  no randomness, no wall-clock reads in the deliverable.
