"""
Calculation module: Provides the Calculation class and CalculationFactory
for creating and performing arithmetic calculations.
"""

from app.operation import add, subtract, multiply, divide

class Calculation:
    """Represents a single arithmetic calculation with two operands and an operation."""

    def __init__(self, a, b, operation):
        """Initialize a Calculation with two operands and an operation function."""
        self.a = a
        self.b = b
        self.operation = operation

    @staticmethod
    def create(a, b, operation):
        """Factory method to create a new Calculation instance."""
        return Calculation(a, b, operation)

    def perform(self):
        """Execute the calculation and return the result."""
        return self.operation(self.a, self.b)

    def __repr__(self):
        """Return a simplified string representation of the calculation."""
        return f"Calculation({self.a}, {self.b}, {self.operation.__name__})"


class CalculationFactory:
    """
    Factory class for creating Calculation instances based on an operation name.
    Maps string operation names to their corresponding operation functions.
    """

    # Mapping of operation names to their function references
    _operations = {
        'add': add,
        'subtract': subtract,
        'multiply': multiply,
        'divide': divide
    }

    @staticmethod
    def create(a, b, operation_name):
        """
        Create a Calculation instance from an operation name string.
        
        Args:
            a: First operand.
            b: Second operand.
            operation_name: String name of the operation (add, subtract, multiply, divide).

        Returns:
            A Calculation instance.

        Raises:
            ValueError: If the operation name is not recognized.
        """
        if operation_name not in CalculationFactory._operations:
            raise ValueError(f"Unknown operation: {operation_name}")
        operation = CalculationFactory._operations[operation_name]
        return Calculation.create(a, b, operation)