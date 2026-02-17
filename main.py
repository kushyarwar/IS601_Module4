"""
Main module: Entry point for the Calculator CLI application.
Implements the REPL (Read-Eval-Print Loop) interface using the App class.
"""

import sys
from app.calculator import Calculator
from app.calculation import CalculationFactory

class App:
    """Command-line calculator application with REPL interface."""

    def start(self):
        """
        Start the REPL loop. Continuously reads user input, processes
        commands (help, history, exit), or performs calculations.
        """
        print("Welcome to the Calculator App. Type 'help' for instructions.")
        
        while True:
            user_input = input(">>> ").strip().lower()

            # Handle special commands
            if user_input == 'exit':
                print("Exiting...")
                break
            
            if user_input == 'help':
                self.show_help()
                continue

            if user_input == 'history':
                self.show_history()
                continue

            # Parse and validate input format (LBYL - check length before processing)
            parts = user_input.split()
            if len(parts) != 3:
                print("Invalid format. Usage: <number1> <number2> <operation>")
                continue

            a_str, b_str, operation_name = parts

            # EAFP - attempt conversion and calculation, handle errors gracefully
            try:
                a = float(a_str)
                b = float(b_str)
                self.calculate(a, b, operation_name)
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An error occurred: {e}")

    def show_help(self):
        """Display help instructions to the user."""
        print("Available commands:")
        print("  <number1> <number2> <operation> - Perform a calculation")
        print("  Operations: add, subtract, multiply, divide")
        print("  history - View past calculations")
        print("  help    - Show this help message")
        print("  exit    - Quit the application")

    def show_history(self):
        """Display the calculation history, or a message if empty."""
        history = Calculator.get_history()
        if not history:
            print("No history available.")
        else:
            for item in history:
                print(item)

    def calculate(self, a, b, operation_name):
        """
        Perform a calculation using CalculationFactory and store it in history.

        Uses EAFP to handle unknown operations (ValueError from factory)
        and division by zero (ValueError from operation).
        """
        try:
            # Use CalculationFactory to create the calculation from the operation name
            calculation = CalculationFactory.create(a, b, operation_name)
            Calculator._add_history(calculation)
            result = calculation.perform()
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__": # pragma: no cover
    App().start()