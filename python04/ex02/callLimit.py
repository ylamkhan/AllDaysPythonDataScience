from typing import Any, Callable


def callLimit(limit: int) -> Callable:
    """
    A decorator factory that limits the number of times a function
    can be called.

    Parameters:
        limit (int): The maximum number of times the decorated function
        can be called.

    Returns:
        Callable: A decorator that wraps a function and restricts its execution
        to the specified number of calls.
    """
    def callLimiter(function: Callable) -> Callable:
        """
        Decorator that wraps the target function and limits its calls.

        Parameters:
            function (Callable): The function to be wrapped and limited.

        Returns:
            Callable: A wrapper function that allows the wrapped function to be
            called up to 'limit' times. Further calls print an error message.
        """
        count = 0

        def limit_function(*args: Any, **kwds: Any) -> Any:
            """
            Wrapper function that tracks and limits calls to
            the original function.

            Parameters:
                *args (Any): Positional arguments to pass
                to the original function.
                **kwds (Any): Keyword arguments to pass
                to the original function.

            Returns:
                Any: The result of the original function if within call limit,
                or None if the limit has been exceeded.
            """
            nonlocal count
            if count < limit:
                count += 1
                return function(*args, **kwds)
            else:
                print(f"Error: {function} call too many times")

        return limit_function

    return callLimiter
