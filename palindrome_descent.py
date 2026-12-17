"""Strict longest decreasing subsequences of compactly stored palindromes."""
from bisect import bisect_left


def _tails(values):
    out = []
    for x in values:
        i = bisect_left(out, x)
        if i == len(out):
            out.append(x)
        else:
            out[i] = x
    return out


def longest(left, center=None):
    """Return (length, left_count, right_count) without expanding the mirror.

    The input is an iterable of integers; an optional integer center is used
    exactly once, in the left part. Ties favor more items in the left part.
    """
    a = list(left)
    if any(type(x) is not int for x in a) or (
            center is not None and type(center) is not int):
        raise TypeError("expected integers")
    rising = _tails(a)
    if center is not None:
        a.append(center)
    falling = _tails(-x for x in a)
    i = len(rising)
    best = (i, 0, i)
    for j, value in enumerate(falling, 1):
        while i and rising[i - 1] >= -value:
            i -= 1
        best = max(best, (j + i, j, i))
    return best
