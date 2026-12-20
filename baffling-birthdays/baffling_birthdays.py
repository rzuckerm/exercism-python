"""Birthday paradox exercise"""

from calendar import isleap
from datetime import date, timedelta
from math import prod
from random import randint

THIS_YEAR = date.today().year


def shared_birthday(birthdates: list[str]) -> bool:
    """Determine if any shared birthdays"""
    return len({tuple(int(part) for part in birthdate.split("-")[1:]) for birthdate in birthdates}) < len(birthdates)


def random_birthdates(number: int) -> list[date]:
    """Generate `number` random birthdates"""

    birthdates = []
    while len(birthdates) < number:
        if not isleap(year := randint(THIS_YEAR - 99, THIS_YEAR)):
            birthdates.append(date(year, 1, 1) + timedelta(days=randint(0, 364)))

    return birthdates


def estimated_probability_of_shared_birthday(number: int) -> float:
    """Estimate probability of a shared birthday for `number` people"""
    return round(100.0 - 100.0 * prod(val / 365.0 for val in range(366 - number, 365)), 6)
