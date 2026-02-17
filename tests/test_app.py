"""Tests for the App REPL interface, covering all commands and error scenarios."""

import pytest
from main import App

def test_app_start_exit_command(monkeypatch, capsys):
    """Test that the 'exit' command terminates the REPL gracefully."""
    monkeypatch.setattr('builtins.input', lambda _: 'exit')
    App().start()
    captured = capsys.readouterr()
    assert "Exiting..." in captured.out

def test_app_help_command(monkeypatch, capsys):
    """Test that the 'help' command displays usage instructions."""
    inputs = iter(['help', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    App().start()
    captured = capsys.readouterr()
    assert "Available commands:" in captured.out
    assert "add, subtract, multiply, divide" in captured.out

def test_app_calculate_addition(monkeypatch, capsys):
    """Test that a valid addition calculation produces the correct result."""
    inputs = iter(['5 5 add', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    App().start()
    captured = capsys.readouterr()
    assert "Result: 10.0" in captured.out

def test_app_unknown_operation(monkeypatch, capsys):
    """Test that an unknown operation name produces an appropriate error."""
    inputs = iter(['5 5 unknown', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    App().start()
    captured = capsys.readouterr()
    assert "Error: Unknown operation: unknown" in captured.out

def test_app_divide_by_zero(monkeypatch, capsys):
    """Test that division by zero is handled with a clear error message."""
    inputs = iter(['5 0 divide', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    App().start()
    captured = capsys.readouterr()
    assert "Error: Cannot divide by zero" in captured.out

def test_app_invalid_input_format(monkeypatch, capsys):
    """Test that input with wrong number of arguments shows format error."""
    inputs = iter(['5 add', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    App().start()
    captured = capsys.readouterr()
    assert "Invalid format" in captured.out

def test_app_invalid_number_input(monkeypatch, capsys):
    """Test that non-numeric operands produce a ValueError message."""
    inputs = iter(['five 5 add', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    App().start()
    captured = capsys.readouterr()
    assert "Error:" in captured.out

def test_app_history_empty(monkeypatch, capsys):
    """Test that viewing history when empty shows an appropriate message."""
    inputs = iter(['history', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    App().start()
    captured = capsys.readouterr()
    assert "No history available" in captured.out

def test_app_history_with_data(monkeypatch, capsys):
    """Test that history displays previous calculations correctly."""
    inputs = iter(['2 2 add', 'history', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    App().start()
    captured = capsys.readouterr()
    assert "Result: 4.0" in captured.out
    assert "Calculation(2.0, 2.0, add)" in captured.out

def test_app_generic_exception(monkeypatch, capsys):
    """Test that unexpected exceptions are caught and reported gracefully."""
    inputs = iter(['1 1 add', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))

    # Monkeypatch float to raise a non-ValueError exception
    def mock_float(value):
        raise OverflowError("Number too large")

    monkeypatch.setattr('builtins.float', mock_float)

    App().start()
    captured = capsys.readouterr()
    assert "An error occurred: Number too large" in captured.out