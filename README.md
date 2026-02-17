# Professional Calculator Command-Line Application

A modular, professional-grade command-line calculator built in Python, featuring a REPL interface, the Factory design pattern, comprehensive error handling using both LBYL and EAFP paradigms, calculation history management, and 100% test coverage enforced via GitHub Actions CI/CD.

## Project Structure

```
IS601_Module4/
├── app/
│   ├── __init__.py
│   ├── calculation/
│   │   └── __init__.py        # Calculation class & CalculationFactory
│   ├── calculator/
│   │   └── __init__.py        # Calculator class with history management
│   └── operation/
│       └── __init__.py        # Arithmetic operation functions
├── tests/
│   ├── __init__.py
│   ├── conftest.py            # Pytest fixtures (auto-clear history)
│   ├── test_operations.py     # Parameterized unit tests for operations
│   ├── test_calculations.py   # Parameterized tests for Calculation, Calculator & Factory
│   └── test_app.py            # REPL / App integration tests
├── .github/
│   └── workflows/
│       └── python-app.yml     # GitHub Actions CI pipeline
├── main.py                    # Application entry point (App class with REPL)
├── requirements.txt
└── README.md
```

## Features

- **REPL Interface**: Continuous Read-Eval-Print Loop for interactive calculator usage.
- **Arithmetic Operations**: Addition, subtraction, multiplication, and division.
- **Special Commands**: `help` to view instructions, `history` to view past calculations, `exit` to quit.
- **CalculationFactory**: Uses the Factory pattern to create `Calculation` instances from string-based operation names, promoting loose coupling and extensibility.
- **Input Validation**: Validates user inputs and provides clear error messages for invalid formats or non-numeric values.
- **Error Handling**: Implements both LBYL and EAFP paradigms:
  - **LBYL (Look Before You Leap)**: The `divide` function checks for zero before performing division (`if b == 0`). The REPL checks input length before parsing (`if len(parts) != 3`).
  - **EAFP (Easier to Ask Forgiveness than Permission)**: The App uses `try/except` blocks around `float()` conversion and calculation execution to handle `ValueError` and unexpected exceptions.
- **Calculation History**: Maintains a session history of all performed calculations, viewable via the `history` command.
- **DRY Principle**: Operations are defined once in the `operation` module and reused across `Calculation`, `CalculationFactory`, and `Calculator` classes.
- **Modular Design**: Code is organized into separate modules (`operation`, `calculation`, `calculator`) for clear separation of concerns and reusability.

## Setup Instructions

### Prerequisites

- Python 3.10 or higher

### Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd IS601_Module4
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Application

```bash
python main.py
```

### Interacting with the Calculator

Once the application starts, enter calculations in the format: `<number1> <number2> <operation>`

**Example session:**

```
Welcome to the Calculator App. Type 'help' for instructions.
>>> help
Available commands:
  <number1> <number2> <operation> - Perform a calculation
  Operations: add, subtract, multiply, divide
  history - View past calculations
  help    - Show this help message
  exit    - Quit the application
>>> 10 5 add
Result: 15.0
>>> 20 4 divide
Result: 5.0
>>> history
Calculation(10.0, 5.0, add)
Calculation(20.0, 4.0, divide)
>>> 10 0 divide
Error: Cannot divide by zero
>>> five 5 add
Error: could not convert string to float: 'five'
>>> exit
Exiting...
```

## Running Tests

### Run all tests:
```bash
pytest tests/
```

### Run tests with coverage report:
```bash
pytest --cov=app --cov=main tests/
```

### Verify 100% coverage:
```bash
coverage report --fail-under=100
```

## Testing Strategy

- **Unit Tests** (`test_operations.py`): Parameterized tests verify each arithmetic operation with positive, negative, zero, and floating-point inputs.
- **Calculation & Factory Tests** (`test_calculations.py`): Parameterized tests verify `Calculation.perform()`, `CalculationFactory.create()`, Calculator history management, and edge cases like empty history and unknown operations.
- **Integration Tests** (`test_app.py`): End-to-end tests for the REPL loop covering all special commands (`help`, `history`, `exit`), valid calculations, invalid input formats, non-numeric inputs, division by zero, unknown operations, and generic exception handling.
- **Coverage Exceptions**: The `if __name__ == "__main__"` block in `main.py` is excluded with `# pragma: no cover` since it is only used for direct script execution.

## Continuous Integration

This project uses GitHub Actions to automatically run tests and enforce 100% test coverage on every push to the `main` branch. The CI pipeline:

1. Checks out the code
2. Sets up Python 3.10
3. Installs `pytest` and `pytest-cov`
4. Runs the full test suite with coverage measurement
5. Fails the build if coverage drops below 100%

## Design Patterns & Principles

- **Factory Pattern**: `CalculationFactory` maps operation name strings to operation functions and creates `Calculation` instances, decoupling the REPL from specific operation implementations.
- **OOP Principles**: Uses classes (`Calculation`, `CalculationFactory`, `Calculator`, `App`) with static methods and encapsulated logic.
- **DRY**: Operations defined once, reused everywhere. History management centralized in `Calculator`.
- **Separation of Concerns**: Operations → Calculations → Calculator → App, each layer with a single responsibility.
