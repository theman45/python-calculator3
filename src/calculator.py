# src/calculator.py
from . import operations

class Calculator:
    def add(self, a, b):
        return operations.add(a, b)

    def subtract(self, a, b):
        return operations.subtract(a, b)

    def multiply(self, a, b):
        return operations.multiply(a, b)

    def divide(self, a, b):
        return operations.divide(a, b)
