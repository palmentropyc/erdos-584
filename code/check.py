#!/usr/bin/env python3
"""Tests of finite steps of PROOF.md.  They are not part of the proof.  Standard library only.
1. Lemma 1, both directions, on every bipartite graph with classes of sizes 3x3, 3x4, 4x4:
   the definition (tested on explicit cycles) against 'two common neighbours'.
2. Lemma 2 and the edge count on small random lifts.
3. The two inequalities of the Claim in Section 5, on a grid of values, with a control that must fail.
4. The lower bound of Section 3 on random graphs."""
import itertools, math, random, sys

def need(ok, msg):
    if not ok:
        print("TEST FAILED:", msg); sys.exit(1)

def cycles(a, b):
    """4-cycles and 6-cycles of K_{a,b}, as bit masks of edges (edge (i,j) = bit i*b+j)."""
    bit = lambda i, j: 1 << (i*b+j)
    c4 = [bit(i, j) | bit(i, l) | bit(k, j) | bit(k, l)
          for i, k in itertools.combinations(range(a), 2) for j, l in itertools.combinations(range(b), 2)]
    c6 = set()
    for I in itertools.combinations(range(a), 3):
        for J in itertools.permutations(range(b), 3):
            c6.add(bit(I[0], J[0]) | bit(I[1], J[0]) | bit(I[1], J[1]) | bit(I[2], J[1]) | bit(I[2], J[2]) | bit(I[0], J[2]))
    return c4, sorted(c6)

def strong_by_definition(g, a, b, c4, c6):
    E = [(i, j) for i in range(a) for j in range(b) if g >> (i*b+j) & 1]
    f = [c for c in c4 if c & g == c]; s = [c for c in c6 if c & g == c]
    for (i, j), (k, l) in itertools.combinations(E, 2):
        p = 1 << (i*b+j) | 1 << (k*b+l)
        if any(c & p == p for c in f): continue
        if i == k or j == l: return False
        if not any(c & p == p for c in s): return False
    return True

def strong_by_neighbours(g, a, b):
    rows = [sum(1 << j for j in range(b) if g >> (i*b+j) & 1) for i in range(a)]
    cols = [sum(1 << i for i in range(a) if g >> (i*b+j) & 1) for j in range(b)]
    for side in (rows, cols):
        act = [r for r in side if r]
        for x, y in itertools.combinations(act, 2):
            if bin(x & y).count("1") < 2: return False
    return True

def part1():
    for a, b in ((3, 3), (3, 4), (4, 4)):
        c4, c6 = cycles(a, b); n = 0
        for g in range(1 << a*b):
            if bin(g).count("1") < 2: continue
            # the criterion with only one vertex on a side: no two edges can lie on a cycle
            d = strong_by_definition(g, a, b, c4, c6)
            m = strong_by_neighbours(g, a, b)
            # two edges at one vertex (a star) have one active vertex on a side; the leaves have one common neighbour
            need(d == m, f"definition and criterion differ on {a}x{b} graph {g}")
            n += d
        print(f"1. {a}x{b}: definition and criterion agree on all graphs with at least 2 edges; {n} strong graphs")

def part2(rng):
    for q, t in ((5, 3), (6, 4), (8, 5)):
        C = [[rng.randrange(t) for _ in range(q)] for _ in range(q)]
        N = {(i, a): {(j, (a+C[i][j]) % t) for j in range(q)} for i in range(q) for a in range(t)}
        need(sum(len(x) for x in N.values()) == q*q*t, "edge count of the lift")
        for i in range(q):
            for a, b in itertools.combinations(range(t), 2):
                need(not (N[i, a] & N[i, b]), "two vertices of one fibre have a common neighbour")
        R = {}
        for u, s in N.items():
            for v in s: R.setdefault(v, set()).add(u)
        for j in range(q):
            for a, b in itertools.combinations(range(t), 2):
                need(not (R[j, a] & R[j, b]), "two vertices of one right fibre have a common neighbour")
        print(f"2. q={q} t={t}: {q*q*t} edges, no common neighbours inside a fibre")

def claim_holds(s, T, D):
    """grid test of the Claim: T = log t, k between t^((s-1)) and t^alpha, x = d/k"""
    al = (s+2)/4
    if (s-1)*T+5 >= al*T: return False                    # k_0 < K is needed; otherwise there is nothing to test
    for f in range(21):
        lk = (s-1)*T+5+(al*T-(s-1)*T-5)*f/20            # log k
        lam = lk+(s+1)*T                                 # log(kqt) with q = t^s
        for h in range(401):
            lx = -(lk-math.log(D))*h/400                 # log x, from 0 down to log(D/k)
            x = math.exp(lx)
            # compare after division by kx, in logarithmic scale for kx
            left = (1-x)*(T-1)+lx                        # g(x)
            kx = math.exp(min(lk+lx, 700))
            if x > 0.5:
                if left < -1e-9: return False
            elif kx*left < lam: return False
    return True

def part3():
    for s in (1.05, 1.25, 1.5, 1.75, 1.9):
        al = (s+2)/4; D = 2*math.ceil((s+2)/(1-al))
        T = 20.0; tried = 0
        while not claim_holds(s, T, D):
            tried += (s-1)*T+5 < al*T
            T *= 1.25
            need(T < 1e6, "Claim fails on the grid for every T tried")
        need(all(claim_holds(s, T*c, D) for c in (1.1, 1.5, 2, 4, 10)), "Claim holds at T but fails later")
        print(f"3. s={s}: Claim holds on the grid at log t = {T:.0f} and at 1.1, 1.5, 2, 4, 10 times this value (D={D}); smaller values with k_0 < K tested: {tried}")
    need(not claim_holds(1.5, 1000.0, 1), "control: with D=1 the Claim must fail")
    print("3. control: with D=1 the Claim fails, as it must")

def part4(rng):
    for n, p in ((60, .3), (120, .2), (200, .15)):
        A = [0]*n; e = 0
        for i, j in itertools.combinations(range(n), 2):
            if rng.random() < p: A[i] |= 1 << j; A[j] |= 1 << i; e += 1
        k = max(bin(A[i] & A[j]).count("1") for i, j in itertools.combinations(range(n), 2)); d = 2*e/n
        need(d >= 2 and k >= d*d/(2*n), "lower bound of Section 3")
        print(f"4. n={n} edges={e}: largest number of common neighbours {k} >= {d*d/(2*n):.2f}")

if __name__ == "__main__":
    rng = random.Random(584)
    part1(); part2(rng); part3(); part4(rng)
    print("ALL TESTS PASSED")
