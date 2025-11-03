import pytest
from calculator import Calculator


def test_sum():
    """Tests the sum method."""
    calculator = Calculator(2,3)
    assert pytest.approx(calculator.sum()) == 5

def test_subtract():
    """Tests the subtract method."""
    calculator = Calculator(2,3)
    assert pytest.approx(calculator.subtract()) == -1

def test_multiply():
    """Tests the multiply method."""
    calculator = Calculator(2,3)
    assert pytest.approx(calculator.multiply()) == 6

def test_divide():
    """Tests the divide method."""
    calculator = Calculator(2,3)
    assert pytest.approx(calculator.divide()) == 2/3

def test_divide_by_zero():
    """Tests the divide method in case of division by zero."""
    calculator = Calculator(2,0)
    assert calculator.divide() == "Error: Division by zero not allowed."

def test_operand_count():
    """Tests the operand count check."""
    with pytest.raises(ValueError) as context:
        calculator = Calculator(2)
    assert "Calculator constructor requires 2 arguments" in str(context.value)

def test_operand_type():
    """Tests the operand type check."""
    with pytest.raises(ValueError) as context:
        calculator = Calculator(2,'a')
    assert "Arguments must be numbers" in str(context.value)

