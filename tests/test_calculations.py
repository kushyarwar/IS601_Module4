"""Tests for the Calculation class, Calculator history, and CalculationFactory."""

import pytest
from app.calculator import Calculator
from app.calculation import Calculation, CalculationFactory
from app.operation import add, subtract, multiply, divide

# Parameterized test for basic calculation logic
@pytest.mark.parametrize("a, b, operation, expected", [
    (10, 5, add, 15),
    (10, 5, subtract, 5),
    (10, 5, multiply, 50),
    (10, 2, divide, 5),
])
def test_calculation_operations(a, b, operation, expected):
    """Test that Calculation.perform() returns the correct result for each operation."""
    calc = Calculation(a, b, operation)
    assert calc.perform() == expected

def test_calculator_add_subtract():
    """Test that add and subtract operations are stored correctly in history."""
    Calculator.add(1, 1)
    Calculator.subtract(2, 1)
    history = Calculator.get_history()
    assert len(history) == 2
    assert history[0].perform() == 2
    assert history[1].perform() == 1

def test_calculator_multiply_divide():
    """Test that multiply and divide operations are stored correctly in history."""
    Calculator.multiply(2, 3)
    Calculator.divide(10, 2)
    history = Calculator.get_history()
    assert len(history) == 2
    assert history[0].perform() == 6
    assert history[1].perform() == 5

def test_calculator_get_last_calculation_empty():
    """Test that get_last_calculation returns None when history is empty."""
    assert Calculator.get_last_calculation() is None

def test_calculator_get_last_calculation_valid():
    """Test that get_last_calculation returns the most recent calculation."""
    Calculator.add(1, 1)
    last = Calculator.get_last_calculation()
    assert last.perform() == 2

def test_calculator_repr():
    """Test the string representation of a Calculation object."""
    calc = Calculation(1, 2, add)
    assert repr(calc) == "Calculation(1, 2, add)"

# CalculationFactory tests
@pytest.mark.parametrize("a, b, op_name, expected", [
    (10, 5, 'add', 15),
    (10, 5, 'subtract', 5),
    (10, 5, 'multiply', 50),
    (10, 2, 'divide', 5),
])
def test_calculation_factory_create(a, b, op_name, expected):
    """Test that CalculationFactory creates correct calculations from operation names."""
    calc = CalculationFactory.create(a, b, op_name)
    assert calc.perform() == expected

def test_calculation_factory_unknown_operation():
    """Test that CalculationFactory raises ValueError for unknown operations."""
    with pytest.raises(ValueError, match="Unknown operation: modulus"):
        CalculationFactory.create(10, 5, 'modulus')