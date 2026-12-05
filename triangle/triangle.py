"""Functions to determine the type of triangle based on its sides."""
Number = int | float


def equilateral(sides: list[Number]) -> bool:
    return _is_valid_triangle(sides) and len(set(sides)) == 1


def isosceles(sides: list[Number]):
    return _is_valid_triangle(sides) and len(set(sides)) <= 2


def scalene(sides: list[Number]):
    return _is_valid_triangle(sides) and len(set(sides)) == 3


def _is_valid_triangle(sides: list[Number]) -> bool:
    return (
        all(side > 0 for side in sides)
        and sides[0] + sides[1] > sides[2]
        and sides[1] + sides[2] > sides[0]
        and sides[0] + sides[2] > sides[1]
    )
