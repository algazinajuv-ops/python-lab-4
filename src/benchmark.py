import csv
import time

from src.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from src.sorting import bubble_sort, merge_sort


def measure_time(sort_func, array, repeats=5):
    times = []

    for _ in range(repeats):
        data = array.copy()

        start = time.perf_counter()
        sort_func(data)
        end = time.perf_counter()
        times.append(end - start)
    return sum(times) / len(times)


def run_benchmark():
    sizes = [100, 1000, 10000]

    sorts = {
        "bubble": bubble_sort,
        "merge": merge_sort,
    }

    generators = {
        "random": generate_random,
        "sorted": generate_sorted,
        "reversed": generate_reversed,
        "nearly_sorted": generate_nearly_sorted,
        "duplicates": generate_duplicates,
    }

    results = []

    for n in sizes:
        for name, generator in generators.items():
            if name in ("random", "nearly_sorted", "duplicates"):
                array = generator(n, seed=42)
            else:
                array = generator(n)
            for sort_name, sort_func in sorts.items():
                elapsed = measure_time(sort_func, array)
                results.append([sort_name, n, name, elapsed])

    return results


def save_results(results):
    with open("benchmark.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["algorithm", "size", "type", "time_seconds"])
        writer.writerows(results)


if __name__ == "__main__":
    save_results(run_benchmark())
