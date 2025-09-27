def add(a, b):
    """Return the sum of two numbers."""
    return a + b

def is_even(n):
    """Return True if a number is even, else False."""
    return n % 2 == 0

def divide(a, b):
    """Return the division of a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
