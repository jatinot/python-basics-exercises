"""Tests for exercise1.py."""

import pytest
from exercises import exercise1

def test_add_positive_numbers():
    """Test adding two positive numbers."""
    assert exercise1.add(2, 3) == 5

def test_add_negative_numbers():
    """Test adding two negative numbers."""
    assert exercise1.add(-2, -3) == -5

def test_add_positive_and_negative_numbers():
    """Test adding a positive and a negative number."""
    assert exercise1.add(2, -3) == -1

def test_add_zero():
    """Test adding zero to a number."""
    assert exercise1.add(5, 0) == 5
    assert exercise1.add(0, 5) == 5

def test_add_large_numbers():
    """Test adding large numbers."""
    assert exercise1.add(1000000, 2000000) == 3000000

def test_add_float_numbers():
    """Test adding float numbers."""
    assert exercise1.add(2.5, 3.5) == 6.0

def test_add_invalid_input():
    """Test adding invalid input (non-numeric)."""
    with pytest.raises(TypeError):
        exercise1.add("a", 2)
    with pytest.raises(TypeError):
        exercise1.add(2, "a")
    with pytest.raises(TypeError):
        exercise1.add("a", "b")