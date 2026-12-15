"""Truncate a phrase to 5 characters"""

from itertools import islice
from unicodedata import iter_graphemes


def truncate(phrase: str) -> str:
    """Truncate a phrase to 5 characters"""
    return "".join(str(cluster) for cluster in islice(iter_graphemes(phrase), 5)).strip()
