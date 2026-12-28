import pytest
from mathutils_ps import is_even

@pytest.mark.parametrize("number", [12, 4, 6, 8, 100])
def test_even_number(number):
    assert is_even(number) is True

@pytest.mark.parametrize("number", [1, 3, 5, 7, 99])
def test_odd_number(number):
    assert is_even(number) is False