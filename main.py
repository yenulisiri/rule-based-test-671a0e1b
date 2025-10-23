class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self) -> None:
        self.result = 0.0
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0.0:
            raise ValueError("Cannot divide by zero.")
        self.result = a / b
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, calculator : uses=None):
        self.calculator = calculator
        self.calculator : uses = calculator : uses
    def __init__(self) -> None:
        self.calculator = Calculator()
    def start(self) -> None:
            print("Welcome to the Python CLI Calculator!")
            while True:
                self.showMenu()
                choice = input("Enter your choice (1-6): ").strip()
                if choice == '6':
                    print("Goodbye!")
                    break
                elif choice == '5':
                    self.calculator.clear()
                    print("Calculator cleared. Result reset to 0.0.")
                elif choice in {'1', '2', '3', '4'}
        :
                    self.performCalculation(choice)
                else:
                    print("Invalid choice. Please select an option from 1-6.")
    def showMenu(self) -> None:
        print("\n--- Calculator Menu ---")
        print(f"Current Result: {self.calculator.getResult():.2f}")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear")
        print("6. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                num_str = input(prompt)
                return float(num_str)
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.")
    def performCalculation(self, choice: str) -> None:
        operations = {
            '1': self.calculator.add,
            '2': self.calculator.subtract,
            '3': self.calculator.multiply,
            '4': self.calculator.divide
        }
        op_symbols = {
            '1': '+',
            '2': '-',
            '3': '*',
            '4': '/'
        }
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        try:
            operation_func = operations[choice]
            result = operation_func(num1, num2)
            print(f"{num1} {op_symbols[choice]} {num2} = {result:.2f}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

