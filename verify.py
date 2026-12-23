"""Finite checks for the stationary spatial law. Python 3.9+, stdlib."""
from fractions import Fraction as Q
from itertools import product


def transfer(a, b):
    return (a-1, b+1) if a > b else (a, b)


def distance(x, y):
    return sum(abs(u-v) for u, v in zip(x, y))


def support(q):
    return all(y <= x+1 for i, x in enumerate(q) for y in q[i+1:])


def event(q, c, i):
    u = list(q)
    if i == 0:
        u[0] = min(c, q[0]+1)
    elif i == len(q):
        u[-1] = max(0, q[-1]-1)
    else:
        u[i-1:i+1] = transfer(q[i-1], q[i])
    return tuple(u)


def local():
    support_tests = coupling_tests = 0
    for c in range(1, 5):
        for x in product(range(c+1), repeat=5):
            if not support(x):
                continue
            for i in range(len(x)+1):
                y = event(x, c, i)
                assert support(y)
                holes = lambda q: tuple(c-u for u in reversed(q))
                assert holes(y) == event(holes(x), c, len(x)-i)
                support_tests += 1
        for a, b, x, y in product(range(c+1), repeat=4):
            u, v = transfer(a, b)
            s, t = transfer(x, y)
            assert distance((u, v), (s, t)) <= distance((a, b), (x, y))
            assert abs(v-t) <= abs(b-y)+(a != x)
            assert abs(max(0, b-1)-max(0, y-1)) == abs(b-y)-((b > 0) != (y > 0))
            coupling_tests += 1
    print("Support and reflection checks", support_tests)
    print("Coupled bond checks", coupling_tests)


def path_tests():
    # Fixed endpoint heights. At each internal update keep every minimizing
    # origin and verify the site inequality whenever the origins reverse.
    n = 5
    initial = []
    for q in product((0, 1), repeat=n):
        heights = [-sum(q[:i]) for i in range(n+1)]
        initial.append((q, heights))
    tests = 0
    for clocks in product(range(1, n), repeat=4):
        rows = []
        for q, h0 in initial:
            h, u = h0.copy(), q
            starts = [{i} for i in range(n+1)]
            for i in clocks:
                lo, hi = h[i-1], h[i+1]+1
                h[i] = min(lo, hi)
                starts[i] = ((starts[i-1] if lo <= hi else set()) |
                             (starts[i+1] if hi <= lo else set()))
                u = event(u, 1, i)
                assert all(h[j]-h[j+1] == u[j] for j in range(n))
            rows.append((u, starts))
        for u, a in rows:
            for v, b in rows:
                for i in range(1, n-1):
                    if max(a[i]) > min(b[i+1]):
                        assert u[i] >= v[i]
                        tests += 1
    print("Reversed-origin comparisons", tests)


def zones():
    # Macroscopic floor order. An upward change a -> b creates a
    # positive-to-negative slope change after tilting by an integer.
    tests = 0
    for floors in product(range(1, 5), repeat=5):
        increasing_step = any(a < b for a, b in zip(floors, floors[1:]))
        tilted_peak = any(2*j-2*a+1 > 0 > 2*j-2*b+1
                          for j in range(5) for a, b in zip(floors, floors[1:]))
        assert tilted_peak == increasing_step
        if not increasing_step:
            endpoints = [sum(a > j for a in floors) for j in range(5)]
            assert endpoints[0] == 5 and endpoints[4] == 0
            for j in range(1, 5):
                assert endpoints[j-1]-endpoints[j] == floors.count(j)
        tests += 1
    print("Critical floor and tilt checks", tests)


def rates_and_slopes():
    # Exponent arithmetic in units of log N for b ~ N^(1/2).
    block, layer, tilt = Q(1, 2), Q(3, 4), Q(1, 100)
    block_error = Q(9, 10)*block
    assert 2*block-layer < block_error
    assert block-tilt-block_error == Q(1, 25)
    assert 1-layer > tilt > 2*Q(1, 400)
    # Interior, tangent and bump identities.
    f = lambda p: p*(1-p)
    for i in range(1, 50):
        g = Q(i, 100)
        v = 1-2*g
        for j in range(101):
            p = Q(j, 100)
            h = p-g
            assert f(p)-f(g) == v*h-h*h
            if h <= v/2:
                for k in range(5):
                    s = h+(v/2-h)*Q(k, 4)
                    assert v*s-s*s >= v*h-h*h
    print("Scaling exponents and parabolic slopes verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    local()
    path_tests()
    zones()
    rates_and_slopes()
