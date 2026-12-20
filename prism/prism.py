"""PRISM exercise"""

from math import inf, sin, cos, hypot, radians

TOL = 1e-6


def find_sequence(start, prisms):
    """Find sequence of prisms hit, using unit vector approach"""
    current = {**start, "id": None}
    ids = []
    while True:
        unit_x, unit_y = cos(radians(current["angle"])), sin(radians(current["angle"]))
        selected_prism, min_dist = None, inf
        eligible_prisms = [prism for prism in prisms if prism["x"] != current["x"] or prism["y"] != current["y"]]
        for prism in eligible_prisms:
            del_x, del_y = prism["x"] - current["x"], prism["y"] - current["y"]
            dist = hypot(del_x, del_y)
            if dist < min_dist and abs((del_x * unit_x + del_y * unit_y) / dist - 1.0) <= TOL:
                selected_prism, min_dist = prism, dist

        if selected_prism is None:
            break

        ids.append(selected_prism["id"])
        current = {**selected_prism, "angle": (current["angle"] + selected_prism["angle"]) % 360.0}

    return ids
