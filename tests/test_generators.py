from src.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)


def test_random():
    array = generate_random(100, 42)
    assert len(array) == 100
    assert all(-1000 <= x <= 1000 for x in array)


def test_sorted():
    assert generate_sorted(5) == [0, 1, 2, 3, 4]


def test_reversed():
    assert generate_reversed(5) == [4, 3, 2, 1, 0]


def test_nearly_sorted():
    array = generate_nearly_sorted(100, 42)
    assert len(array) == 100
    assert sorted(array) == list(range(100))
    assert array != list(range(100))


def test_duplicates():
    array = generate_duplicates(100, 42)
    assert len(array) == 100
    assert all(0 <= x <= 5 for x in array)
    assert len(set(array)) <= 6


def test_same_seed():
    assert generate_random(100, 42) == generate_random(100, 42)
    assert generate_nearly_sorted(100, 42) == generate_nearly_sorted(100, 42)
    assert generate_duplicates(100, 42) == generate_duplicates(100, 42)


def test_different_seed():
    assert generate_random(100, 42) != generate_random(100, 43)
    assert generate_nearly_sorted(100, 42) != generate_nearly_sorted(100, 43)
    assert generate_duplicates(100, 42) != generate_duplicates(100, 43)


def test_empty():
    assert generate_random(0) == []
    assert generate_sorted(0) == []
    assert generate_reversed(0) == []
    assert generate_nearly_sorted(0) == []
    assert generate_duplicates(0) == []


def test_one_element():
    assert len(generate_random(1)) == 1
    assert generate_sorted(1) == [0]
    assert generate_reversed(1) == [0]
    assert generate_nearly_sorted(1) == [0]
    assert len(generate_duplicates(1)) == 1
