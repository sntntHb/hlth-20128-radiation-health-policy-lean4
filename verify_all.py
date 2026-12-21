import random
from fractions import Fraction
rng = random.Random(20128)
for _ in range(5000):
    R0 = Fraction(rng.randint(1, 20), 100); k = Fraction(rng.randint(1, 50), 1000)
    D2 = Fraction(rng.randint(1, 50), 10); D1 = D2 + Fraction(rng.randint(1, 50), 10)
    assert (R0 + k * D1) - (R0 + k * D2) == k * (D1 - D2) > 0
    P = Fraction(rng.randint(10, 500), 1); x1 = Fraction(rng.randint(1, 10), 1); x2 = x1 + Fraction(rng.randint(1, 20), 1)
    assert P / x1 - P / x2 == (P * (x2 - x1)) / (x1 * x2) > 0
assert Fraction(100, 1) - Fraction(100, 4) == 75
print("HLTH-20128 VERIFY_ALL_PASS (5000 trials)")
