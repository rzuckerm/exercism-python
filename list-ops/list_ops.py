"""List operations"""

# pylint: disable=redefined-builtin


def append(list1, list2):
    """Given two lists, add all items in the second list to the end of the first list"""
    return concat([list1, list2])


def concat(lists: list[list]):
    """Given a series of lists, combine all items in all lists into one flattened list"""
    return [val for items in lists for val in items]


def filter(function, list):
    """Given a predicate and a list, return the list of all items for which ``predicate(item)`` is
    True"""
    return [val for val in list if function(val)]


def length(list):
    """Given a list, return the total number of items within it"""
    return sum(1 for _val in list)


def map(function, list):
    """Given a function and a list, return the list of the results of applying ``function(item)``
    on all items"""
    return [function(val) for val in list]


def foldl(function, list, initial):
    """Given a function, a list, and an initial accumulator, fold (reduce) each item into the
    accumulator from the left"""
    acc = initial
    for val in list:
        acc = function(acc, val)

    return acc


def foldr(function, list, initial):
    """Given a function, a list, and an initial accumulator, fold (reduce) each item into the
    accumulator from the right"""
    return foldl(function, reverse(list), initial)


def reverse(list):
    """Given a list, return a list with all the original items, but in reversed order"""
    return list[::-1]
