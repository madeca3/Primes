import matplotlib.pyplot as plt

from prime_logic import get_primes, get_primes_count
from plotting import plot_prime_counting, plot_prime_density, plot_prime_theorem

def main():
    # in inches ????
    size = (12.80,7.20)
    fig, ax = plt.subplots(figsize=size)

    n = 1_000_000
    nums = list(range(n+1))
    primes_count, _ = get_primes_count(n)

    # π(n) means prime counting function

    #plot this dist
    plot_prime_counting(fig, ax, nums, primes_count, "test")
    #plot the prime density
    plot_prime_density(fig, ax, nums, primes_count, "test")
    # plot the prime number theorem check π(n) · ln(n) / n
    plot_prime_theorem(fig, ax, nums, primes_count, "test")

if __name__ == "__main__":
    main()
