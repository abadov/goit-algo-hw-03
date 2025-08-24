import datetime

def get_days_from_today(date: str) -> int | None:
    """
    Converts string to datetime object and calculates days from today.
    :param date: string in format YYYY-MM-DD
    :return: int: difference in days or None if an exception occurs
    """
    try:
        parsed_date = datetime.datetime.strptime(date, '%Y-%m-%d')
    except Exception as e:
        print(f"Something went wrong: {e}")
        return None

    diff = datetime.datetime.now() - parsed_date
    return diff.days

print(get_days_from_today("2022-02-22"))
