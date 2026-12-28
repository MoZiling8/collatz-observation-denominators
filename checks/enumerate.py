"""Stream primitive rotation classes of a given length with integral total.

Run python -B enumerate.py 31, or python -B enumerate.py 36 --through.
The command line uses threshold 1. The layer generator accepts an arbitrary
integer threshold in [1,D] for small cross-checks. Pure Python 3.11+.
"""
import argparse
from math import gcd, isqrt


def canonical(w):
    return min(w[j:] + w[:j] for j in range(len(w)))


def measure(w, D):
    """Return Q, Q0, Q1. Form all rotations and sum all tags directly."""
    F = []
    for j in range(len(w)):
        c = 0
        for i, bit in enumerate(w[j:] + w[:j]):
            if bit:
                c = 3 * c + (1 << i)
        F.append(c)
    q = D // gcd(D, F[0])
    divisor = gcd(D, sum(F))
    q0 = D // divisor
    for j in range(len(w)):
        tag = sum(x * bit for x, bit in zip(F, w[j:] + w[:j]))
        divisor = gcd(divisor, tag)
    return q, q0, D // divisor


def perigee_bounds(n, K, q):
    """Return the simple and the tighter integer bounds, with no real arithmetic."""
    power = 3 ** K
    D = (1 << n) - power
    U = q * K * ((1 << n) + power) // (6 * D)
    lo, hi = 0, U + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if (mid ** K << n) <= (3 * mid + q) ** K:
            lo = mid
        else:
            hi = mid
    return U, lo


def layer(n, K, threshold=1):
    """Yield (canonical word as bytes of 0/1, Q, Q0, Q1) without a seen set."""
    if not 1 <= K < n:
        raise ValueError("Invalid weight")
    power = 3 ** K
    D = (1 << n) - power
    if not 1 <= threshold <= D or not isinstance(threshold, int):
        raise ValueError("Require an admissible layer and 1 <= threshold <= D")
    for q in range(1, isqrt(D * threshold) + 1):
        if D % q:
            continue
        _, bound = perigee_bounds(n, K, q)
        for a in range(1, bound + 1, 2):
            if gcd(q, a) != 1:
                continue
            point = a
            total = weight = 0
            path = bytearray()
            for _ in range(n):
                bit = point & 1
                path.append(bit)
                total += point
                weight += bit
                point = (3 * point + q if bit else point) >> 1
                if point <= a:
                    break
            if len(path) != n or weight != K or point != a:
                continue
            if q // gcd(q, total) > threshold:
                continue
            w = canonical(bytes(path))
            r = canonical(w[::-1])
            forward = measure(w, D)
            backward = measure(r, D)
            if (q, w) > (backward[0], r):
                continue
            yield (w, *forward)
            if w != r:
                yield (r, *backward)


def bound_counts(lengths):
    """Count odd starts before coprimality for the two Q0=1 cutoffs."""
    simple = tight = 0
    for n in lengths:
        for K in range(1, n):
            D = (1 << n) - 3 ** K
            if D < 1:
                break
            for q in range(1, isqrt(D) + 1):
                if D % q == 0:
                    u, v = perigee_bounds(n, K, q)
                    simple += (u + 1) // 2
                    tight += (v + 1) // 2
    return simple, tight


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("--through", action="store_true",
                        help="include all shorter lengths")
    parser.add_argument("--bounds", action="store_true",
                        help="count the two starting ranges without simulating")
    args = parser.parse_args()
    if args.n < 2:
        parser.error("length must be at least 2")
    lengths = range(2 if args.through else args.n, args.n + 1)
    if args.bounds:
        print("Odd starts (simple, tight)", *bound_counts(lengths))
        return
    print("n", "K", "word", "Q", "Q0", "Q1", "miss", sep="\t")
    for n in lengths:
        for K in range(1, n):
            if 3 ** K >= 1 << n:
                break
            for w, q, q0, q1 in layer(n, K):
                print(n, K, "".join(map(str, w)), q, q0, q1,
                      int(q > 1 and q1 == 1), sep="\t", flush=True)


if __name__ == "__main__":
    main()
