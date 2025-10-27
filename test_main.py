import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(10.5, 20.3)
        self.assertEqual(result, 30.8)
        self.assertEqual(self.calculator.getResult(), 30.8)

    def test_add_negative_and_zero(self):
        result = self.calculator.add(-5.5, 0.0)
        self.assertEqual(result, -5.5)
        self.assertEqual(self.calculator.getResult(), -5.5)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(10.5, 3.2)
        self.assertEqual(result, 7.3)
        self.assertEqual(self.calculator.getResult(), 7.3)

    def test_subtract_negative_and_zero(self):
        result = self.calculator.subtract(-5.0, 2.5)
        self.assertEqual(result, -7.5)
        self.assertEqual(self.calculator.getResult(), -7.5)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(3.14, 2.0)
        self.assertEqual(result, 6.28)
        self.assertEqual(self.calculator.getResult(), 6.28)

    def test_multiply_by_zero(self):
        result = self.calculator.multiply(-10.5, 0.0)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_by_positive(self):
        result = self.calculator.divide(-7.5, 2.5)
        self.assertEqual(result, -3.0)
        self.assertEqual(self.calculator.getResult(), -3.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(5.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear_result(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
        self.captured_output = StringIO()

    def tearDown(self):
        self.captured_output.close()

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_addition_operation(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Operation successful. Current result: 15.0", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_subtraction_operation(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Operation successful. Current result: 5.0", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['3', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_multiplication_operation(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Operation successful. Current result: 50.0", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_division_operation(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Operation successful. Current result: 5.0", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_division_by_zero_error(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Error: Cannot divide by zero.", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_clear_operation(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Calculator state cleared. Result reset to 0.0", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_exit_application(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Exiting application. Goodbye!", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['invalid', '1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_number_input(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Invalid input. Please enter a valid floating-point number.", stdout_mock.getvalue())
        self.assertIn("Operation successful. Current result: 15.0", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_menu_choice(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Invalid choice. Please enter a number between 1 and 6.", stdout_mock.getvalue())
        self.assertIn("Exiting application. Goodbye!", stdout_mock.getvalue())

if __name__ == '__main__':
    unittest.main()