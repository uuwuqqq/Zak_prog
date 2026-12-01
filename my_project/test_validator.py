from validator import ValidationError,validate_age
import pytest

def test_high_age():
    with pytest.raises(ValidationError) as inf:
        validate_age(200)
    assert inf.value.field =="age"
    assert inf.value.message == "unreasonably high value"

def test_boundary_ages_are_valid():
    assert validate_age(0) == 0
    assert validate_age(150) == 150
