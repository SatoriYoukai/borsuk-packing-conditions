"""Exact check of the twenty directions in longside.tex. Python 3.10+, keep assertions enabled."""
from fractions import Fraction
from math import factorial

N = 20
K = 4618
G = (1137, 1781, 2100, 2262, 2278, 2136, 1849, 1286)
TOP = max(G)


def constants():
    q = Fraction(1001, 1000)
    k = Fraction(991, 10000)
    assert q ** K >= 101
    for d, g in enumerate(G, 1):
        angle = min(18 * d, 180 - 18 * d - 15)
        x = Fraction(314159 * angle, 100000 * 180)
        lower = sum((-1) ** j * x ** (2 * j + 1) / factorial(2 * j + 1)
                    for j in range(6))
        assert lower > Fraction(309, 1000)
        assert lower >= k * q ** g


# Even index i is a cut. Values i and i+1 are the two log coordinates.
# A None bound means no lower bound. Direction 0 means undecided.
EVEN = range(0, 2 * N, 2)
ARCS = {(i, sign): sorted(
            (((i + 2 * sign * d) % (2 * N), g) for d, g in enumerate(G, 1)),
            key=lambda a: -a[1])
        for i in EVEN for sign in (-1, 1)}


def blocked(p, other):
    return p > 0 or (p > -TOP and other is not None and other > -TOP)


def raise_pair(v, i, p, r):
    """Raise both lower bounds and return whether either changed."""
    changed = False
    if v[i] is None or p > v[i]:
        v[i] = p
        changed = True
    if v[i + 1] is None or r > v[i + 1]:
        v[i + 1] = r
        changed = True
    return changed


def exclude(v, orient):
    """Return the number of excluded leaves. Never accept a survivor."""
    while True:
        changed = False
        split = None
        score = None
        for i in EVEN:
            x, y = v[i], v[i + 1]
            if x is None:
                assert y is None
                continue
            if x > -TOP and y > -TOP:
                return 1
            t = orient[i]
            for sign in ((t,) if t else (-1, 1)):
                for j, g in ARCS[i, sign]:
                    p, r = x + g, y + g
                    if v[j] is not None and (p <= v[j] or r <= v[j + 1]):
                        continue
                    no_p = blocked(p, v[j + 1])
                    no_r = blocked(r, v[j])
                    if no_p and no_r:
                        if t:
                            return 1
                        orient[i] = -sign
                        changed = True
                        break
                    if not t:
                        continue
                    if no_p:
                        p = r - K
                    elif no_r:
                        r = p - K
                    else:
                        priority = 2 * min(p, r) + max(p, r)
                        if score is None or priority > score:
                            score = priority
                            split = (i, j, g)
                        p, r = r - K, p - K
                    if raise_pair(v, j, p, r):
                        changed = True
                if not t and orient[i] != 0:
                    break
            if not t:
                priority = 3 * (x + y) // 2
                if score is None or priority > score:
                    score = priority
                    split = (i,)
        if not changed:
            break

    assert split is not None
    leaves = 0
    if len(split) == 1:
        i = split[0]
        assert orient[i] == 0
        for sign in (1, -1):
            d = orient.copy()
            d[i] = sign
            leaves += exclude(v.copy(), d)
    else:
        i, j, g = split
        assert orient[i] and (j, g) in ARCS[i, orient[i]]
        p, r = v[i] + g, v[i + 1] + g
        for a, b in ((p, p - K), (r - K, r)):
            w = v.copy()
            assert raise_pair(w, j, a, b)
            leaves += exclude(w, orient.copy())
    return leaves


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    constants()
    lower = [None] * (2 * N)
    lower[0], lower[1] = 0, -K
    directions = [0] * (2 * N)
    directions[0] = 1
    print("PASS:", exclude(lower, directions), "excluded leaves")
