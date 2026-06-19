import pytest
from math_utils import divide

def test_divide_valid():
    assert divide(10, 2) == 5

def test_divide_by_zero():
    # This test will fail because dividing by zero raises ZeroDivisionError
    assert divide(5, 0) == 0
