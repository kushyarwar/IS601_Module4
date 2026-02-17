"""Pytest configuration and shared fixtures for the test suite."""

import pytest
from app.calculator import Calculator

@pytest.fixture(autouse=True)
def clear_history():
    """Clear calculation history before every test to ensure test isolation."""
    Calculator.clear_history()