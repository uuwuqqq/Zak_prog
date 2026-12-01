
from calculator import add, multiply, divide
import pytest


def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_add_negative_numbers():
    assert add(-1, -1) == -2


def test_add_wrong_expectation():
    assert add(2, 2) == 4 

def test_test_multiply_integer_by_float():
     a = 4
     b = 2.5
     result = multiply(a,b)
     assert result == 10

def test_divide_zero():
    with pytest.raises(ValueError):
        assert divide(10,0)

def test_divide_zero_with_match():
    with pytest.raises(ValueError, match="divide by zero"):
        assert divide(10,0)
def test_divide_basic():
    assert divide(10,5) == 2.0
