# palindrome-descent

Compute a strict longest decreasing subsequence length and an optimal split
for a palindrome supplied by its left half and optional central integer.
Python 3.10+, standard library only, MIT.

>>> from palindrome_descent import longest
>>> longest([4, 3, 1, 2])
(4, 3, 1)
>>> longest([3, 3], 1)
(2, 2, 0)

The right-hand selection read backwards is strictly increasing in the input
half. For each possible left selection length keep the greatest attainable
last value; for the right selection keep the smallest attainable first
value. Each array is monotone and computed by patience sorting. A linear
two-pointer merge finds the best strict join, preferring more left items
on ties. The optional center belongs to the left selection only. Time
O(n log n), storage O(n). No reconstruction of individual indices.

Run python -m unittest and python -m doctest README.md.
