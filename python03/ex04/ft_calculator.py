class calculator:
    """A calculator class that performs calculations (dot product, addition, subtraction) on two vectors."""
    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        if len(V1) != len(V2):
            raise ValueError("The vectors must be of the same length.")
        result = sum(x * y for x, y in zip(V1, V2))
        print(f"Dot product is: {result}")

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        if len(V1) != len(V2):
            raise ValueError("The vectors must be of the same length.")
        result = [float(x + y) for x, y in zip(V1, V2)]
        print(f"Add Vector is : {result}")

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        if len(V1) != len(V2):
            raise ValueError("The vectors must be of the same length.")
        result = [float(x - y) for x, y in zip(V1, V2)]
        print(f"Sous Vector is: {result}")

