import random

def get_numbers_ticket(start: int, end: int, quantity: int) -> list[int] | None:
    """
    Selects unique numbers from start to end and returns as a sorted list.
    :param start: int: start of the sequence
    :param end: int: end of the sequence
    :param quantity: int: quantity of the selection, can not be negative or bigger than sequence
    :return: list[int]: sorted selection
    """
    if start < 1:
        print("min has to be greater than 0")
        return None
    if end > 1000:
        print("max has to be less than or equal 1000")
        return None
    if start >= end:
        print("min has to be less than max")
        return None

    try:
        population = list(range(start, end + 1))
        selection = random.sample(population, quantity)
        selection.sort()
        print(type(selection))
        return selection
    except Exception as e:
        print(f"Something went wrong: {e}")
        return None


print(get_numbers_ticket(1, 36, 6))
