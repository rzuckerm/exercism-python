"""
Micro-blog exercise
"""

from itertools import islice
from unicodedata import bidirectional, iter_graphemes


def truncate(phrase: str) -> str:
    """
    Truncate a phrase to perceived 5 characters
    """
    phrase = "".join(str(cluster) for cluster in islice(iter_graphemes(phrase), 5))
    return phrase.lstrip() if any(bidirectional(char) in {"R", "AL"} for char in phrase) else phrase.rstrip()
