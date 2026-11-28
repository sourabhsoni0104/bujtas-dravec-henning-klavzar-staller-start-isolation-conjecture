# Target recorded before computation

2026-11-28. Sean Fiscus, Glenn Hurlbert, Eric Myzelev and Travis Pence, *A New Dominating Set Game on Graphs*, arXiv:2504.03448v2, §5, Conjecture 24.

**GUESSED (by the authors).** For integers k,m > 1 with km even, the second player can force a win from the empty position in D(P_k □ P_m).

Here P_j is the path on j vertices and □ is the Cartesian product. Players alternate choosing any previously unchosen vertex. The player whose selection first makes the common set dominate the graph wins. A set dominates when each vertex belongs to it or has a neighbor in it. Selecting a vertex that adds no new domination is legal while the game continues.

[Versioned source](https://arxiv.org/html/2504.03448v2#S5)

## Prior disproof found; investigation closed

**PROVED (previous public result).** The 14-vertex ladder refutes Conjecture 24. The public proof gives a first-player strategy and identifies the four winning openings. This folder records a reproduction only. [Prior result and checks](https://github.com/1337isnot1337/solved-conjectures/tree/main/results/fiscus-grid-game)

**COMPUTER-CHECKED (here).** The compressed-state calculation reproduced Theorems 8 and 9 on cycles of orders 3–15 and paths of orders 2–16 before searching grids. The direct chosen-subset calculation independently found winning openings A2, A6, B2 and B6 (rows A,B; columns 1–7).

**Search record, 2026-11-28.** The arXiv record showed v2 as latest; the authors' earlier posted manuscript calls the statement Conjecture 23. The OpenAlex record W4415980109 showed no indexed citing papers. Searches for the game title returned no entry in OEIS, Erdős Problems, or Google DeepMind's formal-conjectures. Broader searches for the author names, grid conjecture, and counterexample located the public result above. This prior result rules the target out.
