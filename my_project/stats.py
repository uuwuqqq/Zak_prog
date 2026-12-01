def average(numbers: list[float]) -> float:
    """Return the arithmetic mean of numbers.

    Raises ValueError if numbers is empty.
    """
    if not numbers:
        raise ValueError("Cannot compute average of empty list")
    return sum(numbers) / len(numbers)