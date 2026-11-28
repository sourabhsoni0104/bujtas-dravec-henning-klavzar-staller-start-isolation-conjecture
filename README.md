# The Staller-start isolation-game conjecture

**PROVED · unrefereed · AI-assisted.** The Staller-start inequality in Conjecture 5.3 of Bujtás, Dravec, Henning and Klavžar is false. Join a triangle to a six-cycle by one edge. This connected graph has nine vertices, minimum degree two, and Staller-start game isolation number four. The conjectured upper bound is $27/7$. [Proof](PROOF.md)

The same obstruction persists on arbitrarily large connected graphs. For every even $k\ge 0$, the proof constructs a graph of order $7k+9$ and minimum degree two on which Staller can force at least $3k+4$ moves. The family has maximum degree at most four. [Construction and strategy](PROOF.md#an-infinite-family-of-connected-counterexamples)

## Read the proof

The [illustrated paper](staller-start-isolation.pdf) starts with the nine-vertex graph and a table covering every reply to Staller’s opening. The second theorem extends the strategy to arbitrarily large connected graphs. The [LaTeX source](staller-start-isolation.tex) includes both graph drawings. To rebuild the PDF, run `tectonic staller-start-isolation.tex` in this directory.

## Exact source and scope

**GUESSED in the source.** Let $G$ be a graph of order $n$ with minimum degree at least two. Conjecture 5.3 asserts both $\iota_g(G)\le 3n/7$ and $\iota'_g(G)\le 3n/7$. The two quantities are the optimal game lengths with Dominator and Staller starting, respectively. The published statement has no ceiling. The source is Csilla Bujtás, Tanja Dravec, Michael A. Henning and Sandi Klavžar, *Bounds on the game isolation number and exact values for paths and cycles*, arXiv:2507.08503v3, §5, also published in *Discrete Mathematics & Theoretical Computer Science* 28(2), 2026. [Versioned text](https://arxiv.org/html/2507.08503v3#S5) · [Journal DOI](https://doi.org/10.46298/dmtcs.16132)

**PROVED (scope).** This work addresses the entire second inequality, for the game that Staller starts. The first inequality already fails by the source's own Theorem 2.3, which gives $\iota_g(C_6)=3$ and $\iota'_g(C_6)=2$. The six-cycle alone therefore leaves the Staller-start assertion undecided. Conjecture 5.1 in the same paper has the different bound $\lceil 3n/7\rceil$. The nine-vertex example attains that ceiling, and the infinite-family lower bound equals the ceiling at the orders constructed. The rounded conjecture and the tree conjecture (5.4) remain outside the result. [Theorems 2.3 and 3.2 and §5](https://arxiv.org/html/2507.08503v3)

## Reproduction

**COMPUTER-CHECKED.** Run the following command in this directory with Python 3. It uses only the standard library. It first reproduces examples from the source. It then solves the nine-vertex game directly from the played-vertex sets, independently solves it by keeping track of surviving edges, and checks further family members. The proof for arbitrary even $k$ is in the written argument.

```sh
python3 verify.py
```

[Verifier](verify.py) · [Prior-work search and research record](SEARCH.md)


## Lean formalization

**PROVED in Lean 4.36.0.** The [Lean file](lean/IsolationGame.lean) defines a legal move by the surviving edges it removes. It proves that the recursive solver computes the optimal continuation from every residual board: each legal move removes at least one edge, so the initial number of edges suffices as a bound on the remaining number of moves.

For the triangle joined to the six-cycle, the file proves connectedness, simplicity, minimum degree two and an exact Staller-start length of four. The theorem `opening_at_z` checks that the opening is legal and leaves three moves under optimal play. The theorem `response_table` verifies the paper’s reply for every legal Dominator move after that opening. The final theorem `refutes_staller_start_bound` uses the graph to refute the universal inequality after clearing the denominator.

The cycle vertices have labels 0 through 5 in the file. The named vertices `a`, `b` and `z` are 6, 7 and 8. The infinite-family theorem currently has a paper proof. To check the formalized finite result from this directory, run the following commands with Lean installed:

```sh
cd lean
lean -DwarningAsError=true IsolationGame.lean
```

The pinned toolchain uses Lean’s standard library. The finite checks use kernel reduction with `decide`.
