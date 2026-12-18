# Sources and scope

The article gives the mathematical dependencies, including the graph and ordered-link reductions of C. Davis and contributors, the Aharoni–Zerbib conjecture, the bounds of N. F. Martini and the preceding proofs of Javi Lopez. Its references are part of the proof record.

The graph search adapts the author's [earlier reduction search](https://github.com/Javilop/erdos-719-link-covers/blob/6929656f4423321bcf5b69bb7e81b2a28060f6a1/src/graphs9.cpp) and adds the deletion test, variable threshold and direct witness checks. The block systems in the arithmetic checker come from [Section 10 of the preceding paper](https://github.com/Javilop/erdos-719-link-covers/blob/6929656f4423321bcf5b69bb7e81b2a28060f6a1/nine.pdf).

The generator `geng` is part of [nauty and Traces](https://pallini.di.uniroma1.it/) by B. D. McKay and A. Piperno. It is installed separately and used under its own license. No third-party generator is included.

Javi Lopez directed the project. OpenAI Codex was used extensively to develop arguments, write and test programs, search for related work and prepare the manuscript and repository.

The Lean source is adapted from [the previous project](https://github.com/Javilop/erdos-719-link-covers/tree/6929656f4423321bcf5b69bb7e81b2a28060f6a1/formal). The original parts are MIT-licensed. The five definitions in [Statement.lean](formal/Statement.lean) come from Google DeepMind's [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/7f9b65c76dcfa68df420cf2418345bcdad40c19d/FormalConjecturesForMathlib/Combinatorics/Hypergraph/Finite.lean) under the [Apache License 2.0](formal/LICENSE-Formal-Conjectures.txt). The proof imports, namespacing and surrounding declarations were adapted to this project. The upstream definitions themselves are compared verbatim. Lean, Mathlib and their dependencies retain their respective licenses.

The [supplement](pinned.pdf) uses a Steiner quadruple system of order fourteen. The theorem includes a complete check of the displayed construction in [SQS.lean](formal/SQS.lean). The authorship and AI disclosure above extend to the supplement, its formalization and the verification scripts.
