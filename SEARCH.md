# Prior-work search and research record

Search date: 28 November 2026. The target is the **Staller-start inequality** specified separately in Bujtás, Dravec, Henning and Klavžar, arXiv:2507.08503v3, Conjecture 5.3. The search found no prior disproof of this inequality. This is a record of the sources checked; priority is undetermined.

## Source and subsequent work

| Source checked | Finding |
|---|---|
| [arXiv version history](https://arxiv.org/abs/2507.08503) and [published paper](https://doi.org/10.46298/dmtcs.16132) | The record lists v1, v2 and v3. The latest listed revision is 10 June 2026. The published paper and v3 both state the minimum-degree-two inequality without a ceiling. |
| [The source, §§2, 3 and 5](https://arxiv.org/html/2507.08503v3) | Theorem 2.3 already gives a Dominator-start counterexample on the six-cycle. It gives Staller-start length two there. Theorem 3.2 gives the half-order upper bound used to establish the exact value on nine vertices. Proposition 5.2 introduces the two-triangle blocks used in the construction. |
| [OpenAlex citing works](https://api.openalex.org/works?filter=cites%3AW6910719911) | Both the journal DOI and arXiv DOI mapped to W6910719911. Its citing-works query returned one paper, *Total isolation game in graphs*. That paper uses a different domination rule and poses a two-thirds conjecture for its game. [Citing paper](https://arxiv.org/abs/2601.03363) |
| [Brešar et al., *Isolation game on graphs*](https://doi.org/10.1007/s00373-026-03030-y) | Conjecture 3.3 has a ceiling and excludes two-vertex connected components. Its citing literature includes work on total isolation and static isolation problems. Bujtás et al. explicitly restate this earlier conjecture as their 5.1 before giving the strengthened 5.3. |
| Mathematical web searches | Searched combinations of the title, all four author names, arXiv ID, “Staller-start”, “3/7”, “minimum degree”, “Conjecture 5.3”, “counterexample”, “erratum”, “triangle”, “six-cycle”, and “barbell”. Repeated the search after identifying the witness and checked results for public proof repositories. Found the source and related papers. |
| [OEIS](https://oeis.org/search?q=%22game+isolation+number%22), [Erdős Problems](https://www.erdosproblems.com/search/game%20isolation%20number) | Direct searches for “game isolation number” returned no results. |
| [Google DeepMind formal-conjectures](https://github.com/google-deepmind/formal-conjectures), [GitHub](https://github.com/search?q=%222507.08503%22&type=code) | Repository-scoped code searches for “isolation game” and “game isolation number” returned zero matches. The wider code search for the arXiv identifier returned two paper-index files. A GitHub issue search combining “game isolation number” and “3/7” returned zero matches. |

## Exact computation and proof

**COMPUTER-CHECKED.** Before testing constructions, the exploratory solver reproduced the original paper's examples on the six-cycle, four-vertex path and the attached seven-vertex paths of Proposition 3.4. The search of disjoint unions of paths, cycles and cycles with a tail found no violation of the older rounded inequality in its tested range. The parameters and loop bounds are in the draft script. [Exploration](drafts/isolation/search.py)

**COMPUTER-CHECKED.** With the strengthened Staller-start inequality as the target, exact computation on pairs of cycles joined by a bridge found the triangle–six-cycle example. The final verifier separately reproduces cycle and path values and Proposition 5.2 from the target paper, checks the example by two descriptions of legal play, and verifies connected examples of orders 23 and 37. [Verifier](verify.py)

**PROVED.** The two replies in the nine-vertex proof cover every legal first reply by Dominator. For arbitrary even numbers of attached blocks, a counting argument forces either an extra move outside the cycle or a Dominator opening on the cycle. The written strategy establishes the infinite claim. [Proof](PROOF.md)

## Previously resolved target

The earlier grid-game investigation used Fiscus, Hurlbert, Myzelev and Pence, arXiv:2504.03448v2, Conjecture 24. The 14-vertex ladder found in our computation already appeared in a public counterexample with the same winning openings. Work on that target stopped when the prior result was located. The retained draft files document the reproduction. [Draft search record](drafts/grid/TARGET.md) · [Prior public result](https://github.com/1337isnot1337/solved-conjectures/tree/main/results/fiscus-grid-game)
