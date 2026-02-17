"""Tests for the arithmetic operation functions using parameterized tests."""

import pytest
from app.operation import add, subtract, multiply, divide

# Parameterized tests for all operations covering multiple input scenarios
@pytest.mark.parametrize("a, b, expected", [
    (2, 2, 4),
    (0, 5, 5),
    (-1, 1, 0),
    (-3, -7, -10),
    (1.5, 2.5, 4.0),
])
def test_add(a, b, expected):
    """Test addition with various positive, negative, zero, and float inputs."""
    assert add(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (2, 2, 0),
    (10, 5, 5),
    (-1, 1, -2),
    (0, 0, 0),
    (5.5, 2.5, 3.0),
])
def test_subtract(a, b, expected):
    """Test subtraction with various input scenarios."""
    assert subtract(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (2, 2, 4),
    (0, 5, 0),
    (-1, 3, -3),
    (-2, -3, 6),
    (1.5, 4, 6.0),
])
def test_multiply(a, b, expected):
    """Test multiplication with various input scenarios."""
    assert multiply(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (2, 2, 1),
    (10, 5, 2),
    (-6, 3, -2),
    (7, 2, 3.5),
])
def test_divide(a, b, expected):
    """Test division with various input scenarios."""
    assert divide(a, b) == expected

def test_divide_by_zero():
    """Test that dividing by zero raises a ValueError."""
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(1, 0)