# The strong six-cycle problem of Duke, Erdős and Rödl: the exact order for densities n^(-β), 1/3 < β < 1/2

## 1. Definitions and the result

All graphs are finite and simple. A graph H is **strongly C6-connected** if every two distinct edges of H lie together on a cycle of H of length at most 6, and every two distinct edges of H that share a vertex lie together on a 4-cycle of H. All the cycles use edges of H only. (This is the condition on H_1 in Erdős Problem 584 with the cycles inside H_1, as in the 1984 paper; the printed statement does not say where they lie. If they may use other edges of G, Li (arXiv:2606.06522, Theorem 1.3) proves the bound δ³n² for δ much larger than n^(-1/2), and the theorem below does not apply. A graph with one edge satisfies the condition vacuously.)

For a graph G let s(G) be the largest number of edges of a strongly C6-connected subgraph of G. For 0 < β < 1 let

  S_β(n) = min { s(G) : G has n vertices and at least n^(2-β) edges }.

With δ = e(G)/n², Problem 584 asks in its first clause whether s(G) ≫ δ³n²; for δ = n^(-β) this is n^(2-3β).

**Theorem.** For every fixed β with 1/3 < β < 1/2 there are constants c, C > 0, depending only on β, such that for all sufficiently large n

  c n^(1-2β) ≤ S_β(n) ≤ C n^(1-2β).

The lower bound is given by a complete bipartite graph K_{2,k}, so in this range nothing better than K_{2,k} can be guaranteed, up to a constant factor.

The whole proof is by hand. The program in `code/` tests finite steps of it and is not part of the proof.

## 2. What was known

* Duke, Erdős and Rödl (1984) proved S_β(n) ≥ c n^(2-5β) for 0 < β < 1/2, and asked whether 5β can be replaced by 3β. I have not opened the 1984 paper; I quote it from Fox and Sudakov (arXiv:0706.1920), section 3.
* E. Li (arXiv:2606.06522, June 2026), Theorem 1.4: for 1/3 ≤ β < 1/2 and infinitely many n there are graphs with Θ(n^(2-β)) edges in which every strongly C6-connected subgraph has O(n^(2-3β)/(log n)²) edges. The graphs are random cyclic shift-lifts of K_{q,q}. Lemma 7.1 there bounds both sides of such a subgraph by about q/√t (notation of Section 4), up to logarithms; with a union bound over the edges between two sections of that size this gives n^(max(2-4β, 1-3β/2)+o(1)). This step is not in that paper. The gain below should be measured from there: at β = 0.4 the exponents are 0.8 (Li's theorem), 0.4 (this step) and 0.2 (the true order).
* C. Davis and OpenAI Codex (github.com/1337isnot1337/solved-conjectures, results/erdos-584-strong-c6, 11 December 2026, with a Lean proof added on 20 December): for every 0 < β < 1/2 there is η(β) > 0 with S_β(n) = O(n^(2-3β-η)). This answers the question of 1984 in the negative for every fixed β. In that text η ≤ (1-2β)/2, and it says that the optimal exponent remains open. A later file of the repository (branch `research`, erdos-584-prior-art-2026-12-24.md) lists the optimal exponent for 0 < β < 1/2 as an open follow-up question.
* A. Henriksson (Zenodo 24971186, 8 December 2026) treats graphs of girth 6 and 8. For the first clause these have β = 1/2 and contain no 4-cycle.

So the negative answer to the first clause is **not** new. New here, as far as the searches in NOTES.md show, is the correct order of S_β(n) for 1/3 < β < 1/2. The upper bound is smaller than n^(2-3β) by a factor of order n^(1-β).

The construction below is Li's. Lemmas 1 and 2 are Li's Lemmas 5.1 and 5.2, with proofs included so that the text can be read alone. What is different is the count in Sections 5 and 6.

## 3. Lower bound

Let G have n vertices and at least n^(2-β) edges. Its average degree d is at least 2n^(1-β), which is at least 2. By convexity the number of pairs (v, {u,u'}) with u ≠ u' both adjacent to v is at least n·d(d-1)/2 ≥ n d²/4. There are fewer than n²/2 pairs {u,u'}, so some pair has at least d²/(2n) ≥ 2n^(1-2β) common neighbours. For large n this is at least 2. Take the graph K_{2,k} formed by u, u' and k ≥ 2n^(1-2β) common neighbours. Any two of its edges lie on a 4-cycle of it: two edges cover at most two of the k vertices, and u, u' with any two of the k vertices form a 4-cycle. Hence s(G) ≥ 2k ≥ 4n^(1-2β). ∎

## 4. The graphs for the upper bound

Fix β in (1/3, 1/2) and put s = (1-β)/β, so 1 < s < 2. For large n let

  t = ⌊n^β/5⌋, q = ⌊n/(2t)⌋, m = q/t, T = log t.

As n → ∞: q ~ (5/2)n^(1-β), m ~ (25/2) n^(1-2β), and

  (log q)/T → s, (log m)/T → s-1, (log(qt))/T → s+1.   (1)

Let C = (c_ij) be a q × q matrix with entries in Z_t = Z/tZ. The graph G_C is bipartite, with vertices x_{i,a} on the left and y_{j,b} on the right (1 ≤ i, j ≤ q; a, b in Z_t). The edges are x_{i,a} y_{j,a+c_ij}. It has 2qt ≤ n vertices; add isolated vertices to have n. It has q²t edges, and since q ≥ n/(2t) - 1,

  q²t ≥ (n-2t)²/(4t) ≥ (5/4) n^(2-β) (1-2t/n)² ≥ n^(2-β) for large n.

The entries c_ij are chosen independently and uniformly. We show that with probability tending to 1 every strongly C6-connected subgraph of G_C has at most C n^(1-2β) edges.

The vertices x_{i,a} with fixed i form a *left fibre*, and the vertices y_{j,b} with fixed j a *right fibre*. A *section* is a set of vertices on one side with at most one vertex in each fibre.

Let H be a strongly C6-connected subgraph of G_C with at least two edges, and let U and V be the sets of left and right vertices that are not isolated in H.

**Lemma 1.** |U|, |V| ≥ 2. Every two vertices of U have at least two common neighbours in V, and every two vertices of V have at least two common neighbours in U.

*Proof.* Two edges of H lie on a cycle of H, so |U|, |V| ≥ 2. Let u ≠ u' be in U, and take edges uv and u'v' of H. They lie on a cycle of H of length 4 or 6. On such a cycle any two vertices of the same class have a common neighbour w. Now uw and u'w are two edges sharing a vertex, so they lie on a 4-cycle u w u' w' of H, and w' ≠ w is a second common neighbour. The other side is the same. ∎

**Lemma 2.** U and V are sections.

*Proof.* If a ≠ a', the neighbours of x_{i,a} and x_{i,a'} in the right fibre j are y_{j,a+c_ij} and y_{j,a'+c_ij}, which differ. So x_{i,a} and x_{i,a'} have no common neighbour. The same holds in a right fibre. By Lemma 1 no two vertices of U (or of V) are in one fibre. ∎

**Independence.** The pair x_{i,a} y_{j,b} is an edge exactly when c_ij = b - a, which has probability 1/t. If E pairs have E different index pairs (i,j), they are all edges with probability t^(-E). This applies to any set of pairs between two sections.

## 5. The sides of H are small

**Proposition 3.** With probability tending to 1, every strongly C6-connected H ⊆ G_C with at least two edges has max(|U|,|V|) < e⁵m.

*Proof.* The matrix -Cᵀ has the same distribution as C, and exchanging the two sides of G_C gives G_{-Cᵀ}. So it is enough to treat the case |V| ≥ |U| and |V| ≥ e⁵m.

Constants. Put α = (s+2)/4. Since s < 2 we have s/2 < α < 1, and since s > 1 we have α > 3/4. Also s-1 < s/2 < α. Put K = ⌈t^α⌉, k₀ = ⌈e⁵m⌉ and D = 2⌈(s+2)/(1-α)⌉. By (1), k₀ ≤ K for large n.

*Reduction.* Let k = min(|V|, K), so that k₀ ≤ k ≤ K. Let V₀ be any subset of V with k elements. For u in U let d(u) be the number of neighbours of u in V₀, in the graph G_C. By Lemma 1, counting pairs in V₀,

  Σ_{u∈U} d(u)(d(u)-1) ≥ 2k(k-1).

The vertices u with d(u) < D contribute at most D²|U|. If |V| ≤ K then |U| ≤ |V| = k. If |V| > K then k = K, and |U| ≤ q by Lemma 2. So in both cases

  Σ_{u: d(u)≥D} d(u)² ≥ (2-ε)k², where ε = (2+D²)/k₀ + D²q/K².

By (1), and because s < 2α, ε is at most a fixed negative power of t for large n. In particular εT → 0.

Write x(u) = d(u)/k. List the vertices u with d(u) ≥ D in some order and take the shortest initial segment u_1, ..., u_r with S = Σ x_l² ≥ 2-ε, where x_l = x(u_l). As each term is at most 1, S < 3. As x_l ≥ D/k ≥ 1/k, we have r < 3k².

*Counting.* So there is a k in [k₀, K] for which the following exist: a right section V₀ with k vertices; a number r < 3k²; numbers d_1, ..., d_r in [D, k] with 2-ε ≤ S = Σ(d_l/k)² < 3; left vertices u_1, ..., u_r in different fibres; and subsets V_l of V₀ with |V_l| = d_l, such that u_l is adjacent to all of V_l. For given k, r and (d_l), the expected number of such systems is at most

  C(q,k) t^k · Π_l [ qt · C(k,d_l) · t^(-d_l) ],

because all the index pairs are different. There are at most k^r sequences (d_l) for each r. Using C(a,b) ≤ (ea/b)^b, the expected number for a given k is at most

  3k² · (eqt/k)^k · max Π_l A(d_l), where A(d) = kqt · (ek/d)^d · t^(-d),   (2)

and the maximum is over all admissible r and (d_l). Put λ = log(kqt). With x = d/k,

  -log A(d) = kx(T - 1 - log(1/x)) - λ.   (3)

*Claim.* For large n, uniformly in k: if x > 1/2 then -log A(d) ≥ kx²(T-1) - λ. If D/k ≤ x ≤ 1/2 then -log A(d) ≥ kx²(T-1).

For x > 1/2 we have log(1/x) ≤ (1-x)/x ≤ 2(1-x). So T-1-log(1/x) - x(T-1) = (1-x)(T-1) - log(1/x) ≥ (1-x)(T-3) ≥ 0. Multiply by kx and use (3).

For D/k ≤ x ≤ 1/2 put g(x) = (1-x)(T-1) - log(1/x). By (3), -log A(d) = kx²(T-1) + kx·g(x) - λ, so we need kx·g(x) ≥ λ. The function g is concave, so on the interval it is at least the smaller of its values at the ends. Firstly g(1/2) = (T-1)/2 - log 2 ≥ (1-α)T for large n, since 1-α < 1/4. Secondly g(D/k) ≥ T - 1 - DT/k₀ - log K ≥ (1-α)T - O(1), since DT/k₀ → 0 and log K ≤ αT + log 2. Hence kx·g(x) ≥ D((1-α)T - O(1)) ≥ 2(s+2)T - O(1). On the other side λ ≤ log(Kqt) = (α+s+1+o(1))T, and α < 1. So kx·g(x) ≥ λ for large n. This proves the claim.

Since S < 3, fewer than 12 of the x_l are larger than 1/2. So by the claim

  -log Π_l A(d_l) ≥ k(T-1)S - 12λ ≥ k(T-1)(2-ε) - 12λ.

As qt = mt², log((eqt/k)^k) = k(1 + log(m/k) + 2T). So the logarithm of (2) is at most

  k(1 + log(m/k) + 2T - (2-ε)(T-1)) + 12λ + log(3k²) ≤ k(3 + εT + log(m/k)) + 12λ + log(3k²).

Now k ≥ e⁵m gives log(m/k) ≤ -5. So this is at most -(2-εT)k + 12λ + log(3k²). As k ≥ k₀ is at least a fixed positive power of t and λ = O(T), it is at most -k for large n. The sum of e^(-k) over k ≥ k₀ tends to 0. By Markov's inequality the probability that such a system exists tends to 0. ∎

## 6. H has few edges

**Proposition 4.** Put C₁ = 2(s+2)/(2-s). With probability tending to 1 the following holds for all left sections U and right sections V with 1 ≤ |U|, |V| ≤ k₀: the number of edges of G_C between U and V is less than C₁(|U|+|V|) + 1.

*Proof.* Let a = |U|, b = |V| and E = ⌈C₁(a+b)⌉. If ab < E there is nothing to prove. Otherwise the expected number of triples (U, V, F), where F is a set of E edges between U and V, is at most

  (qt)^(a+b) · C(ab,E) · t^(-E) ≤ (qt)^(a+b) · (e·ab/(E t))^E.

Here ab/E ≤ ab/(C₁(a+b)) ≤ min(a,b) ≤ k₀, because C₁ > 1. By (1), log(ek₀/t) = (s-2+o(1))T ≤ -(3/4)(2-s)T for large n. So the logarithm of the expected number is at most

  (a+b)T[ s+1+o(1) - (3/4)(2-s)C₁ ] = (a+b)T[ s+1+o(1) - (3/2)(s+2) ] ≤ -(a+b)T for large n,

since s+1-(3/2)(s+2) = -s/2-2. The sum of t^(-(a+b)) over all a, b ≥ 1 tends to 0. ∎

**End of the proof.** For large n choose C such that the conclusions of Propositions 3 and 4 hold. Let H be a strongly C6-connected subgraph of G_C with at least two edges. Then |U|, |V| ≤ k₀, and U, V are sections. So

  e(H) < 2C₁k₀ + 1 = O_β(m) = O_β(n^(1-2β)).

A subgraph with at most one edge satisfies this too, because n^(1-2β) → ∞. ∎

## 7. Remarks and limits

1. The two lower bounds n^(2-5β) and n^(1-2β) have the same exponent at β = 1/3. The theorem says that the second one is the truth for 1/3 < β < 1/2. For 0 < β < 1/3 the first one is larger and I do not know the truth: the known bounds are n^(2-5β) from below and n^(2-3β-η) from above.
2. The method does not work for β ≤ 1/3. The proof needs an α < 1 with s < 2α, so it needs s < 2, that is β > 1/3. For β < 1/3 the random graphs G_C do contain strongly C6-connected subgraphs of order n^(2-3β) (Li, Proposition 9.1).
3. The constants are not optimised, and "sufficiently large n" is not made explicit.
4. Nothing here is about the second clause of Problem 584 (cycles of length at most 8).
