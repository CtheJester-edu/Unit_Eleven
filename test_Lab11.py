import pytest
from Lab11_cgrusendorf import reduce

# Code by Caleb Grusendorf
#11/4/2025
#This code contains the test cases for a function meant to reduce a degree input by removing all multipuls of 360.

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

