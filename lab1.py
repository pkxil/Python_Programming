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
    if n < 2:
        return False
    elif n == 2:
        return True
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return False

    return True

def union_count_slow(n):
    count = 0
    for d in range(1, n + 1):
        if d % 3 == 0 or d % 5 == 0:
            count += 1

    return count

def union_count_fast(n):
    count = (n // 3) + (n // 5) - (n // 15)

    return count

def roots(a, b, c):
    if a != 0: 
        r_disc = (b**2) - (4*a*c)

        if r_disc >= 0:
            r1 = (-b + sqrt(r_disc)) / (2*a)
            r2 = (-b - sqrt(r_disc)) / (2*a)
            return [r1, r2]
        else:
            return []
    else:
        return []



# sigma_slow and sigma_fast checks
for n in range(1, 501):
    assert sigma_slow(n) == sigma_fast(n), f"mismatch at {n}"

assert sigma_fast(6) == 12
assert sigma_fast(28) == 56
print("all match")

count = sum(1 for n in range(1, 101) if is_prime(n)) # is_prime check
assert count == 25

assert union_count_slow(1000) == union_count_fast(1000) # union count check

# roots check
print(roots(1, -5, 6))

for a, b, c in [(1, -5, 6), (1, 2, 1), (1, 1, -1)]:
    r1, r2 = roots(a, b, c)
    assert isclose(r1 + r2, -b/a)
    assert isclose(r1 * r2, c/a)

assert roots(1, -5, 6) == [3.0, 2.0]