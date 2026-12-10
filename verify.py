#!/usr/bin/env python3
"""Exact check of an upper bound for the Erdos minimum overlap constant C_1b.

C_1b is the largest constant such that

    sup_x  integral_{-1}^{1} f(t) g(x+t) dt  >=  C_1b

for all f, g: [-1,1] -> [0,1] with f + g = 1 on [-1,1] and integral f = 1, where f and g
are extended by zero outside [-1,1].  So any admissible f gives C_1b <= sup_x of that integral.

construction.json holds exactly three fields: N, D and a list H of N integers.  f is the
step function equal to H[i]/D on the i-th of N equal cells of [-1,1] (width 2/N), and
g = 1 - f equals (D - H[i])/D there.

At the grid shift x = 2k/N the integral equals 2*S(k)/(N*D^2), where

    S(k) = sum of H[i]*(D - H[i+k]) over all i with 0 <= i < N and 0 <= i+k < N.

Between two neighbouring grid shifts every cell-against-cell overlap length is affine in x,
so the integral is affine there and its supremum over real x is the maximum over the
2N-1 grid shifts -N < k < N.  Everything below uses integers and fractions.Fraction only.

Usage:  python3 verify.py construction.json
"""
import json
import sys
from fractions import Fraction
from operator import mul

PLACES = 21


def fail(msg):
    print("FAIL: " + msg)
    sys.exit(1)


def no_float(text):
    fail("non-integer number in the file: " + text)


def as_int(v, what):
    if isinstance(v, bool):
        fail(what + " is not an integer")
    if isinstance(v, int):
        return v
    if isinstance(v, str) and v.isascii() and v.isdigit():
        return int(v)
    fail(what + " is not an integer or a string of decimal digits")


def load(path):
    with open(path, encoding="utf-8") as fh:
        d = json.load(fh, parse_float=no_float, parse_constant=no_float)
    if not isinstance(d, dict) or sorted(d) != ["D", "H", "N"]:
        fail("the file must be a JSON object with exactly the fields N, D, H")
    if not isinstance(d["H"], list):
        fail("H is not a list")
    N = as_int(d["N"], "N")
    D = as_int(d["D"], "D")
    H = [as_int(v, "H[%d]" % i) for i, v in enumerate(d["H"])]
    return N, D, H


def ceil_decimal(x, places):
    """Decimal string of the fraction x >= 0 rounded UP to `places` digits."""
    q = 10 ** places
    n = -((-x.numerator * q) // x.denominator)
    return "%d.%0*d" % (n // q, places, n % q)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    path = sys.argv[1]
    print("file: " + path)
    N, D, H = load(path)

    # format
    if N < 1:
        fail("N must be a positive integer")
    if D < 1:
        fail("D must be a positive integer")
    if len(H) != N:
        fail("H has %d entries but N = %d" % (len(H), N))
    print("format: fields N, D, H only; N = %d, D = %d, %d integer heights: OK" % (N, D, len(H)))

    # 0 <= f <= 1
    bad = [i for i, h in enumerate(H) if not 0 <= h <= D]
    if bad:
        fail("%d heights outside [0, D], first at i = %d" % (len(bad), bad[0]))
    print("bounds: 0 <= H[i] <= D for all %d cells: OK" % N)

    # integral of f = sum(H[i]/D) * (2/N) = 1  <=>  2*sum(H) = N*D
    total = sum(H)
    if 2 * total != N * D:
        fail("mass: 2*sum(H) = %d but N*D = %d" % (2 * total, N * D))
    print("mass: 2*sum(H) = N*D = %d, so the integral of f is exactly 1: OK" % (N * D))

    # exact maximum over all 2N-1 grid shifts
    G = [D - h for h in H]
    best, where = -1, []
    for k in range(-(N - 1), N):
        if k >= 0:
            s = sum(map(mul, H[:N - k], G[k:]))
        else:
            s = sum(map(mul, H[-k:], G[:N + k]))
        if s > best:
            best, where = s, [k]
        elif s == best:
            where.append(k)
    print("shifts: S(k) computed exactly for all %d shifts -%d < k < %d" % (2 * N - 1, N, N))

    B = Fraction(2 * best, N * D * D)
    print("max S(k) = %d" % best)
    for k in where:
        x = Fraction(2 * k, N)
        print("maximising shift: k = %d (x = 2k/N = %s); in the convention "
              "T(k) = sum_i H[i]*(D - H[i-k]) this is k = %+d" % (k, x, -k))
    print("B = 2*max S(k)/(N*D^2) = %d/%d (lowest terms)" % (B.numerator, B.denominator))
    print("B rounded up to %d decimal places: %s" % (PLACES, ceil_decimal(B, PLACES)))
    print("VERIFIED: C_1b <= %d/%d <= %s" % (B.numerator, B.denominator, ceil_decimal(B, PLACES)))


if __name__ == "__main__":
    main()
