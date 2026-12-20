from math import isqrt, sqrt, isclose




def sigma_slow(n):
    total = 0
    for d in range(1, n + 1):
        if n % d == 0:
            total = total + d

    return total

def sigma_fast(n):
    total = 0
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            total = total + d
            if d != n // d:
                total = total + (n // d)

    return total

def is_prime(n):
    

for n in range(1, 501):
    assert sigma_slow(n) == sigma_fast(n), f"mismatch at {n}"

assert sigma_fast(6) == 12
assert sigma_fast(28) == 56
print("all match")