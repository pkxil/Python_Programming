from math import gcd

def gcdr(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def nCr(n, r):
    return factorial(n) // (factorial(r) * factorial(n - r))

def factorial(n):
    total = 1
    for i in range(1, n + 1):
        total = total * i
    return total

# gcd test
for i in range(1, 51):
    for j in range(1, 51):
        assert gcdr(i, j) == gcd(i, j)


# nCr tests
assert nCr(5, 2) == 10
assert nCr(10, 3) == 120
assert factorial(5) == 120 and factorial(0) == 1

for i in range(2, 21):
    for j in range(1, i):
        assert nCr(i, j) == nCr(i-1, j-1) + nCr(i-1, j)