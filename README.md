# The Erdős–Sauer bound through fourteen vertices in rank three

**Javi Lopez · 18 December 2026** · [Article (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Verification runs](https://github.com/Javilop/erdos-719-fourteen-vertices/actions/workflows/verify.yml)

For a three-uniform hypergraph on **at most fourteen vertices**, the minimum number of pieces in a partition into tetrahedra and individual edges is at most the extremal number for the tetrahedron. This resolves the entire rank-three range through fourteen in [Erdős Problem 719](https://www.erdosproblems.com/719). The result is partial for the full problem.

For **arbitrary four-set families on any ground set**, if the largest subfamily with no repeated triple has size $m\le 20$, then $3m$ triples suffice to cover the family. This also gives the Erdős–Sauer bound in every rank at least three for hypergraphs in which at most twenty edge-disjoint simplices can be packed.

## How the two bounds fit together

1. Deleting any maximum packing leaves expensive triple links. In each graph link we can rule out reductions above a threshold that depends on the gap between the link packing number and nine.
2. A finite graph table forces a lower bound on the number of four-sets. Averaging three block systems rules out a first failure at packing number twenty.
3. For tetrahedra, counting missing triples leaves one possible failure on fourteen points. It would have 284 triples and packing number 21. The same link table and a count on six points force at least 232 tetrahedra. A block system allows at most 231.

The result at twelve vertices also follows by combining [Martini's large-packing result](https://github.com/rolottr/erdos-719/tree/4092e1a541667117914364fbff71f03997c936e4) with the [earlier small-packing bound](https://github.com/Javilop/erdos-719-link-covers/blob/6929656f4423321bcf5b69bb7e81b2a28060f6a1/paper.pdf). The proof here gives a direct count for twelve and thirteen and a separate argument for fourteen.

## A proof by conditioning on one block

[Twenty-two tetrahedra on fourteen vertices (PDF)](pinned.pdf) · [LaTeX source](pinned.tex)

Every family of at least **284 triples on fourteen vertices** contains at least **22 tetrahedra** with no triple in common. Conditioning a random Steiner quadruple system on a prescribed block forces high pair degrees in each tetrahedron of the complement. A second-moment bound gives too few high degrees. This proof replaces the last case of the article and is formalized from the list of blocks onward, including verification of that list.

## Lean 4.33.1

The [bridge](formal/Bridge.lean) connects the results to the five definitions in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/7f9b65c76dcfa68df420cf2418345bcdad40c19d/FormalConjectures/ErdosProblems/719.lean). Each name below belongs to `Sauer.Links`.

| Lean declaration | Scope | External mathematical premises |
| --- | --- | --- |
| [`twenty_two_packed`](formal/Bridge.lean) | At least 284 triples on 14 vertices give a packing of at least 22 tetrahedra. | None |
| [`through_fourteen_dense`](formal/Bridge.lean) | Rank 3, orders 12–14, packing number at least 21. | None |
| [`through_twenty`](formal/Twenty.lean) | A triple cover of size at most three times the packing number for arbitrary four-set families of packing number at most 20. | `Inputs` |
| [`with_twenty` and `with_local_twenty`](formal/Bridge.lean) | Decomposition bound for rank at least 3 with the stated global or local packing restriction. | `Inputs` |
| [`through_fourteen_points`](formal/Bridge.lean) | Rank 3, every order through 14. | `Inputs` |

The [four fields](formal/Twenty.lean) of `Inputs` are explicit propositions. [`NineCheck`](formal/Nine.lean), `LinkGraphCheck` and `CutGraphCheck` use the preceding paper's computations. [`DeletionCheck`](formal/DeletionTable.lean) uses the graph table in this repository. None is added as an axiom. An axiom report for a theorem with hypotheses checks the implication, and does not establish those hypotheses. The kernel proof for the dense range uses [three-colour constructions](formal/TuranData.lean), [block averaging](formal/Ceiling.lean) and [the new argument](formal/Eighty.lean).

## Independent finite checks

The article contains the mathematical proof. It uses the [nine-and-nineteen result](https://github.com/Javilop/erdos-719-link-covers/blob/6929656f4423321bcf5b69bb7e81b2a28060f6a1/nine.pdf), including its cut bound, and the [sum of link prices](https://github.com/Javilop/erdos-719-link-covers/blob/6929656f4423321bcf5b69bb7e81b2a28060f6a1/eight.pdf). The [earlier verification run](https://github.com/Javilop/erdos-719-link-covers/actions/runs/50181211500) checks the finite computations and Lean reductions for those inputs. The new graph table uses a C++20 search with a separate witness checker. The Python script checks the numerical implications. These programs do not constitute a Lean proof.

| File | What it checks |
| --- | --- |
| [ci/graphs.py](ci/graphs.py) | Generates 100,381,363 graphs up to isomorphism in nine disjoint batches and checks each batch count. The enumeration relies on nauty's `geng`. |
| [src/verify.cpp](src/verify.cpp) | Finds a reduction, or a maximal matching with a cheap residual cover and a reduction after deletion. |
| [src/certificate.hpp](src/certificate.hpp) | Reads the original graph6 record again and tests the witness by direct incidences. Every record is checked before being discarded. |
| [ci/counts.py](ci/counts.py) | Enumerates candidate degree sequences, tests block packings and Turán constructions, isolates the exceptional count, checks all 65,536 six-point patterns with the four fixed triples and verifies the final inequalities. |

The checker rejects a truncated input and three altered witnesses per batch. Only the counts are stored, so a replay regenerates the graphs and witnesses. To interpret the output, column `ordinary` requires a reduction in the input graph. Columns `k1` through `k5` give the strongest deletion test needed for each other graph. A reduction in the original graph also rules it out in every such column.

## Reproduction

Use Python 3.10 or later, a C++20 compiler and [nauty](https://pallini.di.uniroma1.it/). On Ubuntu the required package is `nauty`. The driver looks for `nauty-geng` or `geng` on PATH. The environment variables `GENG`, `CXX` and `CXXFLAGS` override these choices. Leave C++ assertions enabled.

```sh
sha256sum --check SHA256SUMS
python3 -B ci/counts.py
python3 -B ci/graphs.py --workers 3
```

On macOS use `shasum -a 256 -c SHA256SUMS`. To run just one order, append `--order 12`, for example. Compare with [the graph totals](graphs.txt) and [the numerical checks](counts.txt). The proof uses integer arithmetic throughout.

To check Lean on Linux, use the toolchain in [lean-toolchain](formal/lean-toolchain) and run the following in a fresh checkout with Bash, Python 3 and Git. The [workflow](.github/workflows/verify.yml) includes the version-pinned Lean installer.

```bash
set -euo pipefail
python3 -B ci/upstream.py --upstream
python3 -B ci/fetch.py
cd formal
mapfile -t libs < MathlibModules.txt
lake exe cache get "${libs[@]}"
lake build --wfail
lake env lean -DwarningAsError=true Audit.lean > ../axioms.txt
python3 -B ../ci/upstream.py --axioms ../axioms.txt
python3 -B ../ci/negative-lean.py
lake env leanchecker --fresh -v Audit
```

The audit checks 450 axiom reports and runs 28 statement edits against unchanged controls. The mathematical hypotheses of the conditional theorems are listed separately above.

## Credits and licensing

The [source notes](THIRD-PARTY-NOTICES.md) identify prior work, mathematical dependencies and use of AI. Original code is [MIT](LICENSE). The extracted Formal Conjectures definitions are [Apache 2.0](formal/LICENSE-Formal-Conjectures.txt). The articles, explanatory notes and original data are licensed under [CC BY 4.0](LICENSE-DATA).
