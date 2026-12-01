import pytest

from stats import average

def test_average_basic():
    assert average([1,2,3])== 2.0

def test_one_element__basic():
    assert average([1])== 1.0

def test_empty_list():
    with pytest.raises(ValueError,match="empty"):
        average([])

def test_minus():
    assert average([-1,-2,-3]) == -2.0

def test_zero():
    assert average([0,0,0]) == 0.0
def test_float():
    assert average([0.1,0.2,0.3])==pytest.approx(0.2)



