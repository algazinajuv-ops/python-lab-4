import random


def generate_random(n, seed=None):
    rng = random.Random(seed)
    return [rng.randint(-1000, 1000) for _ in range(n)]


def generate_sorted(n):
    return list(range(n))


def generate_reversed(n):
    return list(range(n - 1, -1, -1))


def generate_nearly_sorted(n, seed=None):
    rng = random.Random(seed)
    array = list(range(n))
    if n < 2:
        return array
    for _ in range(max(1, n // 20)):
        i = rng.randrange(n - 1)
        array[i], array[i + 1] = array[i + 1], array[i]
    return array


def generate_duplicates(n, seed=None):
    rng = random.Random(seed)
    return [rng.randint(0, 5) for _ in range(n)]
