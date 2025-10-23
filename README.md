# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers.",
      "The system shall perform subtraction of two floating-point numbers.",
      "The system shall perform multiplication of two floating-point numbers.",
      "The system shall perform division of two floating-point numbers, raising ValueError when the divisor is zero.",
      "The system shall maintain and store the current calculation result of the last performed operation.",
      "The system shall provide functionality to reset the calculator state by setting the stored result to 0.0 upon user selection.",
      "The system shall display a menu with available operations (Addition, Subtraction, Multiplication, Division, Clear, Exit) and the current result.",
      "The system shall handle user menu selections (1-6) and accept/validate floating-point number input, handling invalid entries.",
      "The system shall execute selected operations, get two numbers from the user, perform the operation, and display the result in the format \"num1 operator num2 = result\".",
      "The system shall manage application startup (display welcome message, enter main loop) and graceful termination (display goodbye message upon exit)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second.",
      "The application shall not exceed 50MB of RAM.",
      "The application shall start within 3 seconds.",
      "The system shall handle all input errors gracefully without crashing.",
      "Arithmetic operations shall maintain floating-point precision.",
      "The system shall continue operation after handling errors.",
      "Menu options shall be clearly labeled and numbered.",
      "The system shall provide immediate feedback for all user actions.",
      "Error messages shall be clear and informative.",
      "Users shall be able to return to the main menu after each operation.",
      "The application shall follow object-oriented design principles.",
      "Business logic shall be separated from the user interface.",
      "Code shall include appropriate comments and documentation."
    ],
    "constraints": [
      "Application limited to basic arithmetic operations (addition, subtraction, multiplication, division).",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision.",
      "The application must run on a Python 3.x environment.",
      "The application interface is a command-line terminal/console."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "association",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "control"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start application"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display menu and current result"
        },
        {
          "order": 3,
          "from": "User",
          "to": "CalculatorUI",
          "message": "select operation (e.g., '1' for Addition)"
        },
        {
          "order": 4,
          "from": "CalculatorUI",
          "to": "User",
          "message": "request first number"
        },
        {
          "order": 5,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter num1"
        },
        {
          "order": 6,
          "from": "CalculatorUI",
          "to": "User",
          "message": "request second number"
        },
        {
          "order": 7,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter num2"
        },
        {
          "order": 8,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(num1, num2)"
        },
        {
          "order": 9,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return sum"
        },
        {
          "order": 10,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "getResult()"
        },
        {
          "order": 11,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return current_result"
        },
        {
          "order": 12,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display calculation result (e.g., 'num1 + num2 = result')"
        },
        {
          "order": 13,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display menu and current result"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "A_EndUser"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC_Add"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC_Subtract"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC_Multiply"
          },
          {
            "name": "Perform Division",
            "alias": "UC_Divide"
          },
          {
            "name": "Clear Calculator State",
            "alias": "UC_Clear"
          },
          {
            "name": "View Menu and Result",
            "alias": "UC_ViewMenu"
          },
          {
            "name": "Enter User Input",
            "alias": "UC_EnterInput"
          },
          {
            "name": "Exit Application",
            "alias": "UC_Exit"
          }
        ]
      },
      "associations": [
        {
          "from": "A_EndUser",
          "to": "UC_Add"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Subtract"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Multiply"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Divide"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Clear"
        },
        {
          "from": "A_EndUser",
          "to": "UC_ViewMenu"
        },
        {
          "from": "A_EndUser",
          "to": "UC_EnterInput"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Exit"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-671a0e1b/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-671a0e1b/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
