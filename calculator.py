"""
Simple calculator module with basic arithmetic operations and doctest tests.

You can run the doctests with:
    python -m doctest -v calculator.py
"""

def add(a: float, b: float) -> float:
    """Return the sum of two numbers.

    >>> add(2, 3)
    5
    >>> add(-1, 1.5)
    0.5
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of two numbers (a - b).

    >>> subtract(10, 4)
    6
    >>> subtract(3.5, 7)
    -3.5
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers.

    >>> multiply(3, 4)
    12
    >>> multiply(-2, 0.5)
    -1.0
    """
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers (a / b).

    >>> divide(8, 2)
    4.0
    >>> divide(7, 2)
    3.5
    >>> divide(1, 0)
    Traceback (most recent call last):
    ...
    ZeroDivisionError: Division by zero is not allowed.

    Raises:
        ZeroDivisionError: If the second argument is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return a / b


def main() -> None:
    """Simple interactive calculator loop."""
    print("Simple calculator with doctest. Type 'quit' to exit.")
    while True:
        expression = input("Enter expression (a op b): ").strip()
        if expression.lower() in {"quit", "exit"}:
            print("Bye!")
            break
        try:
            a_str, op, b_str = expression.split()
            a = float(a_str)
            b = float(b_str)
            if op == "+":
                result = add(a, b)
            elif op == "-":
                result = subtract(a, b)
            elif op == "*":
                result = multiply(a, b)
            elif op == "/":
                result = divide(a, b)
            else:
                print("Unsupported operator. Use +, -, * or /.")
                continue
            print(f"Result: {result}")
        except ValueError:
            print("Invalid input. Use format: number operator number")
        except ZeroDivisionError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    # Run doctest when executed directly
    import doctest

    doctest.testmod()
    main()