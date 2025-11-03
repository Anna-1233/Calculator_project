class Calculator:
    """
    A simple calculator class to perform basic mathematical operations for 2 operands.

    Attributes:
        op1 (float): The first operand.
        op2 (float): The second operand.

    Methods:
        sum(): Returns the sum of op1 and op2.
        subtract(): Returns the difference between op1 and op2.
        multiply(): Returns the product of op1 and op2.
        divide(): Returns the quotient of op1 divided by op2.

    Example:
        >>> calculator = Calculator(1.5,3)
        >>> calculator.sum()
        4.5
        >>> calculator.subtract()
        -1.5
        >>> calculator.multiply()
        4.5
        >>> calculator.divide()
        0.5
    """

    def __init__(self, *ops):
        if len(ops) != 2:
            raise ValueError(f"Calculator constructor requires 2 arguments, but {len(ops)} were given.")

        try:
            self.__op1 = float(ops[0])
            self.__op2 = float(ops[1])
        except ValueError:
            raise ValueError(f"Arguments must be numbers.")

    def sum(self):
        return self.__op1 + self.__op2

    def subtract(self):
        return self.__op1 - self.__op2

    def multiply(self):
        return self.__op1 * self.__op2

    def divide(self):
        try:
            if self.__op2 == 0:
                raise ZeroDivisionError(f"Division by zero not allowed.")
            return self.__op1 / self.__op2
        except ZeroDivisionError as zde:
            return f"Error: {zde}"

calculator = Calculator(1,2)
print(f"Sum: {calculator.sum()}")
print(f"Subtract: {calculator.subtract()}")
print(f"Multiply: {calculator.multiply()}")
print(f"Divide: {calculator.divide()}")