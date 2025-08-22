import math


def ft_statistics(*args, **kwargs) -> None:
    """
        You must take in *args a quantity of unknown number
        and make the Mean, Median,
        Quartile (25% and 75%), Standard Deviation and Variance
        according to the **kwargs
        ask.
    """

    def is_valid_data(data):
        return data and all(isinstance(el, (int, float)) for el in data)

    def mean(data):
        """
            Mean = Sum of all values / Number of values
            we can using it for show the averge data and
            it uses for compration between data .
        """
        return sum(data) / len(data)

    def median(data):
        """
            It is the middle value,
            If there is an odd number of values:
            → The middle value is the median.
            If there is an even number of values:
            → The median is the average of the two middle values.
        """
        sorted_data = sorted(data)
        n = len(sorted_data)
        mid = n // 2
        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        return sorted_data[mid]

    def quartile(data):
        """
            The quartiles divide a dataset into four equal parts after it is
            sorted in ascending order. Each quartile represents 25%
            of the data.
        """
        sorted_data = sorted(data)
        n = len(sorted_data)
        mid = n // 2
        lower = sorted_data[:mid]
        upper = sorted_data[mid:] if n % 2 == 0 else sorted_data[mid + 1:]
        return [median(lower), median(upper)]

    def std(data):
        """
            It tells you how spread out the numbers are.
            A small standard deviation means most numbers are close to
            the average.
            A large standard deviation means the numbers are more spread out.
        """
        m = mean(data)
        return math.sqrt(sum((x - m) ** 2 for x in data) / len(data))

    def var(data):
        """
            Variance is a statistical measure that tells
            you how much the values in a dataset differ from the mean.
            It is the average of the squared differences from the mean.
        """
        m = mean(data)
        return sum((x - m) ** 2 for x in data) / len(data)

    if not is_valid_data(args):
        for _ in kwargs:
            print("ERROR")
        return

    mapping = {
        "mean": lambda: print(f"mean : {mean(args)}"),
        "median": lambda: print(f"median : {median(args)}"),
        "quartile": lambda: print(f"quartile : {quartile(args)}"),
        "std": lambda: print(f"std : {std(args)}"),
        "var": lambda: print(f"var : {var(args)}"),
    }

    for key in kwargs.values():
        if key in mapping:
            mapping[key]()
