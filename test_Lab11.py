import pytest
from Lab11_cgrusendorf import reduce


def test_reduce_with_correct_input():
    assert reduce(100) == 100
    assert reduce(460) == 100
    assert reduce(820) == 100

def test_reduce_with_negative_inputs():
    assert reduce(-100) == 260
    assert reduce(-460) == 260
    assert reduce(-820) == 260

def test_reduce_with_strings():
    assert reduce("wrong") == None

def test_reduce_with_zero():
    assert reduce(0) == 0

