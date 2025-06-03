import time
from math import isqrt

# Baseline: basic trial division up to sqrt(i)+1
def prime_baseline(goal: int):
    for i in range(3, goal + 1, 2):
        limit = isqrt(i) + 1
        for j in range(2, limit):
            if i % j == 0:
                break

# Step 1: remove +1 from isqrt, fix loop range instead
def prime_step1(goal: int):
    for i in range(3, goal + 1, 2):
        limit = isqrt(i)
        for j in range(2, limit + 1):  # offset loop instead of +1 above
            if i % j == 0:
                break

# Step 2: skip numbers divisible by 3 early
def prime_step2(goal: int):
    for i in range(3, goal + 1, 2):
        if i % 3 == 0:
            continue
        limit = isqrt(i)
        for j in range(2, limit + 1):
            if i % j == 0:
                break

# Step 3: full 6k ± 1 optimization
def prime_step3(goal: int):
    for i in range(3, goal + 1, 2):
        if i % 3 == 0:
            continue
        limit = isqrt(i)
        j = 5
        while j <= limit:
            if i % j == 0 or i % (j + 2) == 0:
                break
            j += 6

# Run benchmark for each method
def benchmark(func, label, goal):
    start = time.time()
    func(goal)
    duration = time.time() - start
    print(f"{label:<25} | Time: {duration:.6f} sec")
    return duration

# Run benchmarks
def run_all_benchmarks(goal: int):
    print(f"\nBenchmarking with goal = {goal:,}\n")
    benchmark(prime_baseline, "Baseline", goal)
    benchmark(prime_step1, "Step 1: isqrt fix", goal)
    benchmark(prime_step2, "Step 2: skip %3", goal)
    benchmark(prime_step3, "Step 3: 6k ± 1", goal)

if __name__ == "__main__":
    run_all_benchmarks(10**8)  # You can increase this for bigger benchmarks
