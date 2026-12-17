from itertools import product
from random import Random
from unittest import TestCase
from palindrome_descent import longest


def oracle(a, center):
    b = a + ([] if center is None else [center])
    split = len(b)
    b += a[::-1]
    dp = []
    for i, x in enumerate(b):
        n, j = max([dp[t] for t in range(i) if b[t] > x] + [(0, 0)])
        dp.append((n + 1, j + (i < split)))
    n, j = max(dp + [(0, 0)])
    return n, j, n - j


class Tests(TestCase):
    def test_exhaustive(self):
        for n in range(7):
            for a in product(range(3), repeat=n):
                for c in [None, 0, 1, 2]:
                    self.assertEqual(longest(iter(a), c), oracle(list(a), c))

    def test_differential(self):
        r = Random(127)
        for _ in range(280):
            a = [r.randrange(-10, 11) for _ in range(r.randrange(80))]
            c = r.choice([None, r.randrange(-12, 13)])
            self.assertEqual(longest(a, c), oracle(a, c))

    def test_big(self):
        self.assertEqual(longest([10**90], -1), (2, 2, 0))

    def test_reject(self):
        for x in (True, 2.0, "3"):
            with self.assertRaises(TypeError):
                longest([x])
