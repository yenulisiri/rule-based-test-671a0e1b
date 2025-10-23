import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI  # Import actual classes from main.py


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_functionality(self):
        result = self.calculator.add(5.0, 3.0)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_subtract_functionality(self):
        result = self.calculator.subtract(10.0, 4.0)
        self.assertEqual(result, 6.0)
        self.assertEqual(self.calculator.getResult(), 6.0)

    def test_multiply_functionality(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_divide_functionality(self):
        result = self.calculator.divide(20.0, 5.0)
        self.assertEqual(result, 4.0)
        self.assertEqual(self.calculator.getResult(), 4.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

    def test_get_result(self):
        self.calculator.add(5.0, 2.0)
        self.assertEqual(self.calculator.getResult(), 7.0)

    def test_clear(self):
        self.calculator.add(5.0, 2.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('builtins.print')
    def test_start_add_and_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Goodbye!")

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_start_clear_and_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Goodbye!")

    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    @patch('builtins.print')
    def test_start_subtract_and_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Goodbye!")

    @patch('builtins.input', side_effect=['3', '10', '5', '6'])
    @patch('builtins.print')
    def test_start_multiply_and_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Goodbye!")

    @patch('builtins.input', side_effect=['4', '10', '5', '6'])
    @patch('builtins.print')
    def test_start_divide_and_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Goodbye!")
        
    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('builtins.print')
    def test_start_divide_by_zero_and_exit(self, mock_print, mock_input):
        self.ui.start()
        self.assertIn("Error: Cannot divide by zero.", ' '.join([str(call.args) for call in mock_print.call_args_list]))
        mock_print.assert_called_with("Goodbye!")

    @patch('builtins.input', side_effect=['invalid', '6'])
    @patch('builtins.print')
    def test_start_invalid_choice_and_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Goodbye!")

    @patch('builtins.input', side_effect=['1', 'invalid', '5', '6'])
    @patch('builtins.print')
    def test_get_number_input_invalid_input(self, mock_print, mock_input):
        with self.assertRaises(StopIteration):
            self.ui.performCalculation('1')

    @patch('builtins.input', side_effect=['1', '5', 'abc', '6'])
    @patch('builtins.print')
    def test_perform_calculation_invalid_input(self, mock_print, mock_input):
        with self.assertRaises(StopIteration):
            self.ui.performCalculation('1')
    
    @patch('builtins.input', side_effect=['1', '5', '2', '6'])
    @patch('builtins.print')
    def test_perform_calculation_add(self, mock_print, mock_input):
        self.ui.start()
        self.assertIn("5.0 + 2.0 = 7.00", ' '.join([str(call.args) for call in mock_print.call_args_list]))
        mock_print.assert_called_with("Goodbye!")

    @patch('builtins.input', side_effect=['2', '5', '2', '6'])
    @patch('builtins.print')
    def test_perform_calculation_subtract(self, mock_print, mock_input):
        self.ui.start()
        self.assertIn("5.0 - 2.0 = 3.00", ' '.join([str(call.args) for call in mock_print.call_args_list]))
        mock_print.assert_called_with("Goodbye!")

    @patch('builtins.input', side_effect=['3', '5', '2', '6'])
    @patch('builtins.print')
    def test_perform_calculation_multiply(self, mock_print, mock_input):
        self.ui.start()
        self.assertIn("5.0 * 2.0 = 10.00", ' '.join([str(call.args) for call in mock_print.call_args_list]))
        mock_print.assert_called_with("Goodbye!")

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('builtins.print')
    def test_perform_calculation_divide(self, mock_print, mock_input):
        self.ui.start()
        self.assertIn("10.0 / 2.0 = 5.00", ' '.join([str(call.args) for call in mock_print.call_args_list]))
        mock_print.assert_called_with("Goodbye!")

if __name__ == '__main__':
    unittest.main()