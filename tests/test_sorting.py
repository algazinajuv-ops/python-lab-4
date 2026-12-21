from src.sorting import bubble_sort, merge_sort


def test_empty():
    assert bubble_sort([]) == []
    assert merge_sort([]) == []


def test_one_element():
    assert bubble_sort([2]) == [2]
    assert merge_sort([1]) == [1]


def test_sorted_list():
    assert bubble_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert merge_sort([6, 7, 9, 10]) == [6, 7, 9, 10]


def test_revese_sort():
    assert bubble_sort([9, 5, 2, 1]) == [1, 2, 5, 9]
    assert merge_sort([9, 8, 7, 6, 5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_sort_list():
    assert bubble_sort([4, 2, 5, 7, 3]) == [2, 3, 4, 5, 7]
    assert merge_sort([9, 5, 3, 7, 2, 1]) == [1, 2, 3, 5, 7, 9]


def test_dublicates():
    assert bubble_sort([4, 2, 6, 2, 7, 2]) == [2, 2, 2, 4, 6, 7]
    assert merge_sort([4, 3, 2, 2, 4, 4, 5]) == [2, 2, 3, 4, 4, 4, 5]


def test_negative_numbers():
    assert bubble_sort([-3, 2, -5, 0, 1]) == [-5, -3, 0, 1, 2]
    assert merge_sort([-4, 3, -2, 0, 5]) == [-4, -2, 0, 3, 5]


def test_original_list():
    array = [5, 3, 1, 4, 2]
    bubble_sort(array)
    assert array == [5, 3, 1, 4, 2]
    merge_sort(array)
    assert array == [5, 3, 1, 4, 2]


def test_random_list():
    import random

    generator = random.Random(42)
    for _ in range(10):
        array = [generator.randint(-100, 100) for _ in range(100)]
        assert bubble_sort(array) == sorted(array)
        assert merge_sort(array) == sorted(array)
