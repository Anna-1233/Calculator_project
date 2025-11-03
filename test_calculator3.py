import pytest
from calculator import Calculator


@pytest.mark.parametrize(
    "op1,op2,expected",
    [
        (1, 2, 3),
        (4, 5, 9),
        (7, 8, 15),
        (8, 9, 17),
        (9, 10, 19),
    ]
)

def test_sum(op1, op2, expected):
    """Test the sum function."""
    calculator = Calculator(op1,op2)
    assert pytest.approx(calculator.sum()) == expected


@pytest.mark.parametrize(
    "op1,op2,expected",
    [
        (1, 2, -1),
        (4, 5, -1),
        (7, 8, -1),
        (8, 9, -1),
        (9, 10, -1),
    ]
)

def test_subtract(op1, op2, expected):
    """Test the subtract function."""
    calculator = Calculator(op1,op2)
    assert pytest.approx(calculator.subtract()) == expected


@pytest.mark.parametrize(
    "op1,op2,expected",
    [
        (1, 2, 2),
        (4, 5, 20),
        (7, 8, 56),
        (8, 9, 72),
        (9, 10, 90),
    ]
  )

def test_multiply(op1, op2, expected):
    """Test the multiply function."""
    calculator = Calculator(op1,op2)
    assert pytest.approx(calculator.multiply()) == expected


@pytest.mark.parametrize(
    "op1,op2,expected",
    [
        (10, 2, 5),
        (14, 7, 2),
        (72, 8, 9),
        (88, 11, 8),
        (900, 100, 9),
    ]
)

def test_divide(op1, op2, expected):
    """Test the divide function."""
    calculator = Calculator(op1,op2)
    assert pytest.approx(calculator.divide()) == expected


def test_divide_by_zero():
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
