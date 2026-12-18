"""Reverse Unicode string"""

from unicodedata import iter_graphemes


def reverse(text):
    """Reverse Unicode string"""
    return "".join(str(cluster) for cluster in list(iter_graphemes(text))[::-1])
