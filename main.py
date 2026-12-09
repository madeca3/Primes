
#a prime is a number only divisible by itself and 1.
# a better way of doing this is the Sieve of Eratosthenes https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes
def get_primes(n: int) -> list[int]:
    if n <= 1:
        raise ValueError("N must be >= 2")
    primes = [2]
    for i in range(3,n+1):
        is_prime = True
        for p in primes:
            # dont need to check prime greater that sqrt(i)
            if p**2 > i:
                break
            if i % p == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(i)
    return primes

def main():
    primes = get_primes(30)
    print(primes)

if __name__ == "__main__":
    main()
