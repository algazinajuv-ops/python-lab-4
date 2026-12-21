import csv

from src.benchmark import measure_time, save_results
from src.sorting import bubble_sort, merge_sort


def test_measure_time():
    array = [5, 3, 1, 2, 4]
    assert measure_time(bubble_sort, array) >= 0
    assert measure_time(merge_sort, array) >= 0


def test_repeats():
    calls = []

    def sorting(array):
        calls.append(1)
        return array

    measure_time(sorting, [3, 2, 1], repeats=5)
    assert len(calls) == 5


def test_original_list():
    array = [5, 3, 1, 2, 4]
    measure_time(bubble_sort, array)
    assert array == [5, 3, 1, 2, 4]
    measure_time(merge_sort, array)
    assert array == [5, 3, 1, 2, 4]


def test_independent_copies():
    array = [3, 2, 1]
    copies = []

    def sorting(data):
        copies.append(data)
        assert data == [3, 2, 1]
        data.clear()

    measure_time(sorting, array, repeats=5)

    assert array == [3, 2, 1]
    assert len({id(data) for data in copies}) == 5


def test_save_results(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    results = [
        ["bubble", 100, "random", 0.001],
        ["merge", 100, "random", 0.0001],
    ]

    save_results(results)

    with open("benchmark.csv", newline="") as file:
        rows = list(csv.reader(file))

    assert rows[0] == ["algorithm", "size", "type", "time_seconds"]
    assert rows[1] == ["bubble", "100", "random", "0.001"]
    assert rows[2] == ["merge", "100", "random", "0.0001"]
