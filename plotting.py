import math
from matplotlib.axes import Axes
from matplotlib.figure import Figure

def plot_prime_counting(fig: Figure, ax: Axes, nums: list[int], primes_count: list[int], file_name: str) -> None:
    #setup
    ax.set_xlabel("n")
    ax.set_ylabel("π(n)")
    ax.set_title("Prime Counting Function")
    ax.grid(True)
    # data
    ax.step(nums, primes_count)
    # linear
    # ax.plot([0,nums[-1]], [0,primes_count[-1]])

    path = "images/" + file_name + "_prime_counting.png"
    fig.savefig(path)
    ax.clear()

def plot_prime_density(fig: Figure, ax: Axes, nums: list[int], primes_count: list[int], file_name: str) -> None:
    #setup
    ax.set_xlabel("n")
    ax.set_ylabel("π(n)/n")
    ax.set_title("Prime Density")
    ax.grid(True)
    # data
    ratios = []
    for i in range(1,len(nums)):
        ratios.append(primes_count[i]/nums[i])

    ax.set_xscale("log")
    ax.plot(nums[1:], ratios)

    path = "images/" + file_name + "_prime_density.png"
    fig.savefig(path)
    ax.clear()

def plot_prime_theorem(fig: Figure, ax: Axes, nums: list[int], primes_count: list[int], file_name: str) -> None:
    #setup
    ax.set_xlabel("n")
    ax.set_ylabel("(π(n)*ln(n))/n")
    ax.set_title("Prime Number Theorem Check")
    ax.grid(True)
    # data
    ratios = []
    for i in range(2,len(nums)):
        ln = math.log(nums[i])
        ratios.append((primes_count[i]*ln)/nums[i])

    ax.set_xscale("log")
    ax.plot(nums[2:], ratios)
    ax.axhline(1, linestyle="--")

    path = "images/" + file_name + "_prime_theorem.png"
    fig.savefig(path)
    ax.clear()
