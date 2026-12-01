from calculator import add
import pytest


def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_add_negative_numbers():
    assert add(-1, -1) == -2


def test_add_wrong_expectation():
    assert add(2, 2) == 5  # úmyslně špatně