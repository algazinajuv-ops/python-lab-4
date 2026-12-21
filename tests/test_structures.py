import pytest

from src.structures import Stack


def test_push():
    stack = Stack()
    stack.push(5)
    assert len(stack) == 1
    assert stack.peek() == 5


def test_pop_lifo():
    stack = Stack()
    stack.push(5)
    stack.push(2)
    stack.push(1)
    stack.push(4)
    assert len(stack) == 4
    assert stack.pop() == 4
    assert stack.pop() == 1
    assert stack.pop() == 2
    assert stack.pop() == 5
    assert len(stack) == 0


def test_peek_donot_delete():
    stack = Stack()
    stack.push(5)
    stack.push(2)
    stack.push(1)
    stack.push(4)
    assert stack.peek() == 4
    assert stack.peek() == 4
    assert len(stack) == 4


def test_len():
    stack = Stack()
    assert len(stack) == 0
    stack.push(5)
    stack.push(2)
    assert len(stack) == 2
    stack.pop()
    assert len(stack) == 1
    stack.pop()
    assert len(stack) == 0


def test_bool():
    stack = Stack()
    assert bool(stack) == False
    stack.push(5)
    assert bool(stack) == True
    stack.pop()
    assert bool(stack) == False


def test_empty_pop():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.pop()


def test_empty_peek():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.peek()
