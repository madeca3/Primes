import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.figure import Figure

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

def plot(fig: Figure, ax: Axes, nums: list[int], primes_count: list[int], file_name: str) -> None:
    #setup
    ax.set_xlabel("N")
    ax.set_ylabel("Number of Primes <= N")
    ax.set_title("Prime Counting Function")
    ax.grid(True)
    #data
    ax.step(nums, primes_count)
    ax.plot([0,nums[-1]], [0,primes_count[-1]])

    path = "images/" + file_name + ".png"
    fig.savefig(path)
    ax.clear()



def main():
    # in inches ????
    size = (12.80,7.20)
    fig, ax = plt.subplots(figsize=size)

    n = 1_000_000
    nums = list(range(n+1))
    primes_count, _ = get_primes_count(n)

    plot(fig, ax, nums, primes_count, "test")

if __name__ == "__main__":
    main()
