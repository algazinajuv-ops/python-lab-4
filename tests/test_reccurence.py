import pytest

from src.recurrence import fast_power_iterative, fast_power_recursive


def test_ordinary_power():
    assert fast_power_recursive(2, 10) == 1024
    assert fast_power_iterative(2, 10) == 1024


def test_zero_power():
    assert fast_power_iterative(2, 0) == 1
    assert fast_power_recursive(9, 0) == 1


def test_odd_power():
    assert fast_power_recursive(3, 5) == 243
    assert fast_power_iterative(3, 5) == 243


def test_neg_base():
    assert fast_power_iterative(-2, 10) == 1024
    assert fast_power_recursive(-2, 10) == 1024
    assert fast_power_recursive(-2, 9) == -512
    assert fast_power_iterative(-2, 9) == -512


def test_comparasing_func():
    assert fast_power_iterative(6, 10) == fast_power_recursive(6, 10)


def test_negative_power():
    with pytest.raises(ValueError):
        fast_power_iterative(2, -3)


def test_fraction_power():
    with pytest.raises(TypeError):
        fast_power_iterative(2, 0.5)
    with pytest.raises(TypeError):
        fast_power_recursive(2, 0.5)
