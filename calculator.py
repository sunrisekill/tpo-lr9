from math import isqrt


class Calculator:
    def add(self, a, b):
        return a + b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    def is_prime_number(self, number: int) -> bool:
        if number < 2:
            return False
        return all(number % divisor != 0
                   for divisor in range(2, isqrt(number) + 1))
