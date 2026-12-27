# Notes

## How this result came about
The aim was the full question (is there a c > 0 such that the first clause holds for δ = n^(-c)?). While working on it I found, on 27 December 2026, that C. Davis and OpenAI Codex had already published a negative answer for every fixed 0 < β < 1/2 (11 December 2026, Lean proof 20 December). What remains of my work is the exact order for 1/3 < β < 1/2.

## Attempts that failed (full question, before finding that source)
- Behrend-type graphs: left classes 1..r, vertex b joined to b + i·s in class i for s in a set without solutions of js' = is + (j-i)s''. Subsets of one neighbourhood become small, but a suitable choice of labels ("averaged section") avoids all conflicts.
- Paraboloid graphs over the integers: the same escape, because the sign of the second-order term gives a transitive order on the classes.
- Anisotropic quadratic forms over finite fields: always stop at β = 1/3.
- For a positive answer at fixed density with an absolute constant: the triangle removal lemma cleans one side, but cleaning the other side damages the first again. Not solved.

## Sources opened
- arXiv:2606.06522 (Li), full text. Lemmas 5.1, 5.2, Theorem 1.4, Section 9.
- arXiv:2610.34307 (Gao and Zhao): cycles of length at most 6 without the 4-cycle condition.
- arXiv:0706.1920 (Fox and Sudakov): introduction and concluding remarks; source of the quotation of the 1984 paper. The 1984 paper itself was NOT opened (its host does not allow automated access).
- github.com/1337isnot1337/solved-conjectures: results/erdos-584-strong-c6 (README, proof, audit, sources) and issue 1347; README of results/fox-sudakov-eight-cycles (cycles of length at most 8, a different condition).
- Zenodo 24971186 (A. Henriksson, title "584"): graphs of girth 6 and 8.
- The same repository, branch `research`, research/erdos-open-problem-screening/erdos-584-prior-art-2026-12-24.md: calls every reading of 584 resolved and lists the optimal strong-C6 exponent for 0 < β < 1/2 as an open follow-up. This note settles it for 1/3 < β < 1/2.
- READMEs of AItoBit/erdos584-palomar, Drag0ndddd1118/erdos-584-mathdb-verification and davidbp87-droid/erdos-584-d5q-obstruction-table (read by the referee): nothing on this order.
- github.com/plasma-ai/erdos, page E0584. erdosproblemaday.com: report on 584 and the one submission (the graphs D(5,q), second clause).

## Searches (27 December 2026)
- prior.py: "Duke Erdős Rödl cycle-connected" (only the two arXiv papers above), "strongly C6-connected subgraph", "strongly C6-connected", "strong six-cycle connectivity", "edges on short cycles subgraph four-cycle six-cycle density random lift", "every two edges cycle of length at most six four-cycle subgraph exponent", "Erdős Problem 584": nothing else on this object among the DataCite results; OpenAlex answered 429 (too many requests), so it is not covered.
- arXiv API: "cycle-connected" with "Duke", "Duke-Erdos-Rodl", "C_6-connected", "random lift" with "short cycles": the papers above and nothing else relevant.
- ghprior.sh 584 "cycle-connected"; ghtree.py 584; zfile.py 584 (43 records, 2 kept, not mathematics on this problem); ztitle.py 584 (Henriksson).
- None contains the order n^(1-2β) for 1/3 < β < 1/2.

## Checks
- The numbers of strongly C6-connected graphs on 3+3, 3+4 and 4+4 vertices with at least two edges are 25, 110 and 941. With the empty and one-edge graphs these are 35, 123 and 958, the numbers published independently in eliottcassidy2000/math (12 December 2026).

## Doubts
- The proof was checked by its author and by a second Claude agent, not by a human mathematician.
- The result is a sharpening for a range where the answer to the question was already known to be negative.

## After the referee's report (27 December 2026, a second Claude agent with its own programs)
- It re-derived the proof and found no error. Its own tests of finite steps agree.
- Changed: the texts now say that the cycles must lie inside H (with cycles in G the answer is different, by Li's Theorem 1.3), what this result does not change, the 1982 result, the exact form of Li's Theorem 1.4, the shorter argument that already gives part of the gain, the section number in Fox and Sudakov, and part 3 of code/check.py, whose grid was empty or reversed at log t = 20 for s = 1.75 and 1.9.
- Not covered: papers that cite these ones (OpenAlex and Semantic Scholar refused the queries); the papers of 1982, 1984 and 1992 themselves.
