"""
Calculator module: Provides the Calculator class which manages calculation
history and exposes static methods for performing arithmetic operations.
"""

from app.calculation import Calculation
from app.operation import add, subtract, multiply, divide
from typing import List

class Calculator:
    """
    A calculator that performs arithmetic operations and maintains a history
    of all calculations performed during the session.
    """

    history: List[Calculation] = []

    @staticmethod
    def _add_history(calculation: Calculation):
        """Append a calculation to the history list."""
        Calculator.history.append(calculation)

    @staticmethod
    def get_history():
        """Return the full list of past calculations."""
        return Calculator.history

    @staticmethod
    def clear_history():
        """Clear all calculations from the history."""
        Calculator.history.clear()

    @staticmethod
    def get_last_calculation():
        """Return the most recent calculation, or None if history is empty."""
        if Calculator.history:
            return Calculator.history[-1]
        return None

    @staticmethod
    def add(a, b):
        """Create and perform an addition calculation, storing it in history."""
        calculation = Calculation.create(a, b, add)
        Calculator._add_history(calculation)
        return calculation.perform()

    @staticmethod
    def subtract(a, b):
        """Create and perform a subtraction calculation, storing it in history."""
        calculation = Calculation.create(a, b, subtract)
        Calculator._add_history(calculation)
        return calculation.perform()

    @staticmethod
    def multiply(a, b):
        """Create and perform a multiplication calculation, storing it in history."""
        calculation = Calculation.create(a, b, multiply)
        Calculator._add_history(calculation)
        return calculation.perform()

    @staticmethod
    def divide(a, b):
        """Create and perform a division calculation, storing it in history."""
        calculation = Calculation.create(a, b, divide)
        Calculator._add_history(calculation)
        return calculation.perform()