"""Deterministic examples and finite checks of the CHSH limit."""
from fractions import Fraction
from itertools import product
from math import sqrt

import numpy as np


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def close(value, reference):
    np.testing.assert_allclose(value, reference, rtol=0, atol=2e-11, equal_nan=False)


def score(contrast):
    return 2 * np.sqrt(1 + contrast**2)


def ratios(a):
    p = np.diag(a).real
    arithmetic = 2 * abs(a) / (p[:, None] + p)
    geometric = abs(a) / np.sqrt(p[:, None] * p)
    np.fill_diagonal(arithmetic, 0)
    np.fill_diagonal(geometric, 0)
    return arithmetic, geometric


def full_trace(a, A, B):
    """Embed the coefficient matrix in the entire bipartite space."""
    d = len(a)
    rho = np.zeros((d*d, d*d), dtype=complex)
    rho[::d+1, ::d+1] = a
    return np.sum(rho * np.kron(A, B).T).real


def column_scores(a, left, right):
    p = np.diag(a).real
    z = 2*a/(p[:, None]+p)
    terms = left[0].T * (right[0]+right[1]).T + left[1].T * (right[0]-right[1]).T
    return (z*terms).real.sum(axis=1)


def random_checks():
    rng = np.random.default_rng(4227)

    def observable(d):
        q, _ = np.linalg.qr(rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d)))
        values = rng.choice([-1., 1.], size=d)
        if rng.random() < .5:
            values *= rng.random(d)
        return (q*values) @ q.T.conj()

    trials = 0
    for d, n in [(2, 1), (3, 2), (2, 3), (4, 2), (3, 3)]:
        for _ in range(24):
            g = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
            a = g @ g.T.conj()
            a /= a.trace()
            c, v = (x.max() for x in ratios(a))
            block = a
            for _ in range(n-1):
                block = np.kron(block, a)
            row_max = ratios(block)[0].max(axis=1)
            close(row_max.max(), c if n == 1 else max(c, v*v))
            A, B, C, D = (observable(len(block)) for _ in range(4))
            rows = column_scores(block, (A, B), (C, D))
            reference = full_trace(block, A, C+D) + full_trace(block, B, C-D)
            close(np.diag(block).real @ rows, reference)
            require(np.all(abs(rows) <= score(row_max)+2e-11), "column upper bound")
            trials += 1
    print(f"{trials} complex block checks passed")


def match(n, k):
    """Cover a binary weight class by one-exchange pairs and at most one word."""
    if k in (0, n):
        return [], "1"*k + "0"*(n-k)
    left, x = match(n-1, k)
    right, y = match(n-1, k-1)
    if x and y:
        # Map the ones of y to all but one of the ones of x.
        target = x.replace("1", "0", 1)
        old = sorted(range(n-1), key=y.__getitem__)
        new = sorted(range(n-1), key=target.__getitem__)
        order = dict(zip(new, old))

        def permute(t):
            return "".join(t[order[i]] for i in range(n-1))

        right = [(permute(a), permute(b)) for a, b in right]
        y = permute(y)
    pairs = [("0"+a, "0"+b) for a, b in left] + [("1"+a, "1"+b) for a, b in right]
    if x and y:
        return pairs + [("0"+x, "1"+y)], None
    if x:
        return pairs, "0"+x
    return pairs, ("1"+y if y else None)


def matching_checks():
    for n in range(1, 13):
        seen = set()
        for k in range(n+1):
            pairs, last = match(n, k)
            for x, y in pairs:
                require(sum(i != j for i, j in zip(x, y)) == 2, "non-exchange pair")
            words = [x for pair in pairs for x in pair] + ([last] if last else [])
            for x in words:
                require(len(x) == n and x.count("1") == k, "wrong weight")
                require(x not in seen, "repeated word")
                seen.add(x)
        require(seen == set(map("".join, product("01", repeat=n))), "incomplete cover")
    print("Every binary weight class through 12 copies passed")


def explicit_measurements():
    a = np.array([[.9, .24j], [-.24j, .1]])
    X = np.array([[0., 1.], [1., 0.]])
    Y = np.array([[0., -1j], [1j, 0.]])
    Z = np.diag([1., -1.])
    close(full_trace(a, X, Y), -.48)
    c, v = (x.max() for x in ratios(a))
    close([c, v], [.48, .8])
    t = v**2
    idx = np.ix_([1, 2], [1, 2])
    tests = []
    for local in (Z, X, (Z+t*X)/sqrt(1+t*t), (Z-t*X)/sqrt(1+t*t)):
        test = np.eye(4)
        test[idx] = local
        close(test @ test, np.eye(4))
        tests.append(test)
    A, B, C, D = tests
    block = np.kron(a, a)
    # Outcomes are +1 on the failed subspace spanned by 00 and 11.
    value = full_trace(block, A, C+D) + full_trace(block, B, C-D)
    accepted = block[idx].trace().real
    close(value, 2 + accepted*(score(t)-2))
    ten = score(t)-(score(t)-2)*(1-accepted)**10
    print(f"One copy {score(c):.8f}, exchange attempt {value:.8f}, "
          f"ten attempts {ten:.8f}, limit {score(t):.8f}")


def three_copy_comparison():
    # Equality at seven distinct rational points identifies degree <= 6.
    for k in range(7):
        r = Fraction(k, 6)
        x = 2*r-1
        polynomial = 1-24*r**2+80*r**3-120*r**4+96*r**5-32*r**6
        require(polynomial-x*x == x*x*(1-x**4)/2, "three-copy polynomial")
    print("Three-copy polynomial identity passed in rational arithmetic")


if __name__ == "__main__":
    explicit_measurements()
    three_copy_comparison()
    matching_checks()
    random_checks()
