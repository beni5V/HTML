def sieve(n):
    """Return (list of all primes from 2 to n, number of crossings)."""
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    is_prime[1] = False
    crossings = 0
    p = 2
    while p * p <= n:

        p = p + 1
    primes = []

    return primes, crossings

all_primes, crossings = sieve(99)
codes = []

print("Team codes (two-digit primes):", codes)
print("How many codes:", len(codes))
if len(codes) > 0:
    print("Smallest:", codes[0], " Largest:", codes[-1])
print("Crossings made by the sieve up to 99:", crossings)
print("Time: O(n log log n) for the sieve. Space: O(n) for the True/False list.")
