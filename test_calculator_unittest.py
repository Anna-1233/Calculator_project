import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):
    """Tests for Calculator class. """

    def setUp(self):
        """Set up the test before each test."""
        self.calculator = Calculator(1.5,0.5)

    def test_sum(self):
        """Test the sum function."""
        self.assertAlmostEqual(self.calculator.sum(), 2, places=8)

    def test_subtract(self):
        """Test the subtract function."""
        self.assertAlmostEqual(self.calculator.subtract(), 1, places=8)

    def test_multiply(self):
        """Test the multiply function."""
        self.assertAlmostEqual(self.calculator.multiply(), 0.75, places=8)

    def test_divide(self):
        """Test the divide function."""
        self.assertAlmostEqual(self.calculator.divide(), 3, places=8)

    def test_divide_by_zero(self):
        """Test the divide function in case of zero division."""
        calculator = Calculator(10,0)
        self.assertEqual(calculator.divide(), "Error: Division by zero not allowed.")

    def test_operand_count(self):
        """Test the operand count check."""
        with self.assertRaises(ValueError) as context:
            calculator = Calculator(10)
        self.assertIn("Calculator constructor requires 2 arguments", str(context.exception))

    def test_operand_type(self):
        """Test the operand type check."""
        with self.assertRaises(ValueError) as context:
            calculator = Calculator(10,'a')
        self.assertIn("Arguments must be numbers", str(context.exception))

    if __name__ == "__main__":
        unittest.main()  # pragma: no cover







