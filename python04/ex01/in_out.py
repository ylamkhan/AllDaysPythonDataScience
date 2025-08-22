def square(x: int | float) -> int | float:
    """Returns the square of the input number."""
    return x * x


def pow(x: int | float) -> int | float:
    """Returns the cube of the input number (x raised to the power of 3)."""
    return x ** x


def outer(x: int | float, function) -> object:
    """
    Returns a callable that applies the given function to the value x
    an increasing number of times on each call.

    Parameters:
        x (int | float): The base value to which the function will be applied.
        function (callable): A function that takes and returns a number.

    Returns:
        inner (function): A closure that applies the function more times
        per call.
    """
    count = 0

    def inner() -> float:
        nonlocal count
        result = function(x)
        for _ in range(count):
            result = function(result)
        count += 1
        return result

    return inner
