# Erdős Problem 584, first clause: the exact order for δ = n^(-β), 1/3 < β < 1/2

A graph is strongly C6-connected if every two of its edges lie on a cycle of length at most 6 in it, and on a 4-cycle in it when they share a vertex. The cycles must lie inside the graph itself. Problem 584 asks whether every graph with n vertices and δn² edges has such a subgraph with ≫ δ³n² edges.

Result (proved by hand, PROOF.md): for each fixed β with 1/3 < β < 1/2, the largest number of edges that can be guaranteed in every graph with n vertices and at least n^(2-β) edges has order n^(1-2β). The lower bound comes from complete bipartite graphs K_{2,k}. This is below δ³n² by a factor of order n^(1-β).

The negative answer itself was known: E. Li (arXiv:2606.06522) for 1/3 ≤ β < 1/2, and C. Davis with OpenAI Codex (December 2026) for all 0 < β < 1/2. The new part is the exact order in the range 1/3 < β < 1/2. The random graphs used are Li's.

- `PROOF.md`: definitions, earlier work, full proof, limits.
- `code/check.py`: tests of finite steps (not part of the proof).
- `run_all.sh`: runs the tests; Python 3 and perl, no packages, about one second.
- `NOTES.md`: searches and doubts.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it.
