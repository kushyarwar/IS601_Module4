"""
Operations module: Defines basic arithmetic operations.
Each function takes two numeric arguments and returns the result.
"""

def add(a, b):
    """Return the sum of a and b."""
    return a + b

def subtract(a, b):
    """Return the difference of a and b."""
    return a - b

def multiply(a, b):
    """Return the product of a and b."""
    return a * b

def divide(a, b):
    """
    Return the quotient of a divided by b.
    Uses LBYL (Look Before You Leap) to check for division by zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b