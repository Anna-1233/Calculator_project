class Calculator:
    def __init__(self, op1:float, op2:float):
        self.op1 = op1
        self.op2 = op2

    def sum(self):
        return self.op1 + self.op2

    def substract(self):
        return self.op1 - self.op2

    def multiply(self):
        return self.op1 * self.op2

    def divide(self):
        return self.op1 / self.op2


calculator = Calculator(1.5,3)
print(calculator.sum())
print(calculator.substract())
print(calculator.multiply())
print(calculator.divide())



