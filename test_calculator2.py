import pytest
from calculator import Calculator


@pytest.fixture
def calculator():
    return Calculator(2,3)

def test_sum(calculator):
    assert pytest.approx(calculator.sum()) == 5

def test_subtract(calculator):
    assert pytest.approx(calculator.subtract()) == -1

def test_multiply(calculator):
    assert pytest.approx(calculator.multiply()) == 6

def test_divide(calculator):
    assert pytest.approx(calculator.divide()) == 2/3

def test_divide_by_zero(calculator):
    calculator = Calculator(2,0)
    assert calculator.divide() == "Error: Division by zero not allowed."

def test_operand_count(calculator):
    with pytest.raises(ValueError) as context:
        calculator = Calculator(2)
    assert "Calculator constructor requires 2 arguments" in str(context.value)

def test_operand_type(calculator):
    with pytest.raises(ValueError) as context:
        calculator = Calculator(2,'a')
    assert "Arguments must be numbers" in str(context.value)






