import matplotlib.pyplot as plt

#a prime is a number only divisible by itself and 1.
# a better way of doing this is the Sieve of Eratosthenes https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes
def get_primes(n: int) -> list[int]:
    if n <= 1:
        raise ValueError("N must be >= 2")
    primes = [2]
    for i in range(3,n+1):
        is_prime = True
        for p in primes:
            # dont need to check prime greater than sqrt(i)
            if p**2 > i:
                break
            if i % p == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(i)
    return primes

#create a list of count of primes at index value
def get_primes_count(n: int) -> tuple[list[int], list[int]]:
    primes = get_primes(n)
    count = 0
    primes_count: list[int] = []
    for i in range(n+1):
        if count < len(primes) and i == primes[count]:
            count += 1

        primes_count.append(count)
    return (primes_count, primes)


def main():
    fig, ax = plt.subplots()

    n = 100
    nums = list(range(n+1))
    primes_count, primes = get_primes_count(n)

    ax.step(nums, primes_count)
    plt.show()
    print(primes)

if __name__ == "__main__":
    main()
