# A Staller-start counterexample in the isolation game

**PROVED · unrefereed · AI-assisted.** There are connected graphs of arbitrarily large order and minimum degree two on which Staller, moving first, can force more than three sevenths of the order in moves. The nine-vertex example has optimal length four. Both arguments below work without a computer.

## The game

For a set of played vertices $X$, delete $X$ and all of its neighbors. Call the edges between the remaining vertices *surviving edges*. A move at $v$ is legal precisely when the closed neighborhood $N[v]$ contains an endpoint of a surviving edge. The move removes every such edge. The game ends when no edges survive. Dominator minimizes the number of moves and Staller maximizes it. A previously played vertex can never be legal again because its entire closed neighborhood was already deleted. A dominated but unplayed vertex can still be legal. Write $\iota'_g(G)$ for the optimal length with Staller starting. [Source, §1 and Conjecture 5.3](https://arxiv.org/html/2507.08503v3#S5)

## The nine-vertex counterexample

**PROVED.** Join a triangle $abz$ to a six-cycle $c_0c_1\ldots c_5c_0$ by the single edge $ac_0$. The graph is connected. The endpoints of the joining edge have degree three and the other seven vertices have degree two.

Staller opens at $z$. This dominates the whole triangle and leaves every cycle vertex undominated. Dominator has two types of reply. Cycle subscripts below are taken modulo six.

| Dominator plays | Staller replies | An edge still surviving after move three |
|---|---|---|
| A cycle vertex $c_i$ | $c_{i+1}$ | $c_{i+3}c_{i+4}$ |
| The triangle vertex $a$ | $c_1$ | $c_3c_4$ |

In the first row $c_{i+1}$ reaches the newly exposed end $c_{i+2}$ of the three undominated consecutive vertices. In the second row Dominator reaches only $c_0$ on the cycle, and Staller reaches $c_1$ and $c_2$. Both replies remove a surviving edge. The remaining triangle vertex $b$ cannot reach the cycle. These cases exhaust Dominator's legal replies.

There must therefore be a fourth move. For the matching upper bound, Theorem 3.2 of the source gives $\iota'_g(G)\le |V(G)|/2$ for every connected graph. An integer at most $9/2$ is at most four. Hence $\iota'_g(G)=4>27/7$. [Theorem 3.2](https://arxiv.org/html/2507.08503v3#S3)

## An infinite family of connected counterexamples

**PROVED.** For every even integer $k\ge 0$ there is a connected graph $G_k$ with $7k+9$ vertices, minimum degree two and maximum degree at most four such that

$$
\iota'_g(G_k)\ge 3k+4
=\frac{3|V(G_k)|+1}{7}.
$$

**Construction.** Retain the nine-vertex graph above. For $k>0$, attach a path of new vertices $h_1,\ldots,h_k$ by the edge $bh_1$. At each $h_i$ take two disjoint new triangles and join $h_i$ to one designated vertex of each. Call $h_i$ and its two triangles a block. This uses the seven-vertex construction in Proposition 5.2 of the source. The only edges from any block to its exterior are incident with its hub $h_i$. Each hub has at most two path neighbors and two triangle neighbors. The construction adds seven vertices per block and gives the asserted degrees and connectivity. [Proposition 5.2](https://arxiv.org/html/2507.08503v3#S5)

**Three moves per block.** Staller can guarantee that each block receives at least three moves. The two non-designated vertices of either private triangle form an edge for which only a move inside that triangle can dominate an endpoint. Thus each of the two triangles must receive a move. Staller also ensures that the hub is played, as follows.

- If Staller first plays in an untouched block, she selects its hub. Each designated triangle vertex is still undominated and incident with a private edge, so this is legal even if a neighboring hub has already dominated the hub itself.
- If Dominator first plays in a block and selects its hub, the requirement is already met. If he selects a triangle vertex, Staller immediately plays the hub. It still reaches the designated vertex of the other, untouched triangle. No outside move can have dominated that vertex.

Here an untouched block means that no vertex belonging to it has been selected. Once the hub has been played, Staller has no further obligation to respond there. The two private edges still require one move in each triangle over the course of the game.

**The first move on the cycle.** Staller again opens at $z$. For the count, put the six cycle vertices and $a$ in one set $R$. Only moves in $R$ can dominate a cycle vertex. Any first move in $R$ dominates at most three consecutive cycle vertices, leaving a surviving cycle edge. At least two moves in $R$ are therefore necessary. If Dominator is the first to play in $R$, Staller uses the corresponding reply in the nine-vertex table. This is legal whatever has happened in the blocks, and forces at least three moves in $R$.

Staller can combine these rules into a single strategy. She makes the specified immediate response if Dominator first enters $R$ or opens a fresh block at a triangle vertex. A single move cannot trigger both obligations. Otherwise, until someone first plays in $R$, she chooses a legal block move whenever one exists, opening at the hub if the block is untouched. If no block move exists, she may play in $R$, where the intact cycle supplies a legal move. After $R$ has been opened, she continues to enforce the block rule and otherwise takes any legal move, opening at the hub whenever she starts a fresh block.

**Counting.** Suppose this strategy allowed the game to finish in at most $3k+3$ moves. The opening at $z$, the three moves required in each block, and the two required in $R$ already account for $1+3k+2$ moves. Equality would be necessary throughout. In particular, nobody could have played $b$, and Staller would have to be the first to play in $R$, since a Dominator opening there costs at least three moves.

Immediately before that purported Staller move there can be no legal block move, by her strategy. Legal moves only disappear as surviving edges are removed. Hence all $3k$ block moves have already been played. Besides them, only the opening at $z$ has occurred. Since $k$ is even, $1+3k$ is odd. It is Dominator's turn, a contradiction.

Staller thus forces at least $3k+4$ moves. Multiplying by seven gives $21k+28>21k+27=3|V(G_k)|$. This proves the strict violation for every even $k$.
