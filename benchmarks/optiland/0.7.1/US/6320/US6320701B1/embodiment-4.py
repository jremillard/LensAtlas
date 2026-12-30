"""Zoom lens, 11 elements, 7.77 to 74.63 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21, d23
    1: (3.04, 27.77, 4.88, 2.73, 6.835869),
    2: (29.03, 1.78, 7.61, 0.0, 6.82291),
}


def rows(d5, d10, d13, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (66.832, 3.0, 1.84665),  # 1
        (35.296, 8.7, 1.71299),
        (-405.213, 0.18, None),
        (35.301, 4.58, 1.62041),
        (76.398, d5, None),  # 5
        (-245.608, 1.06, 1.834),
        (10.163, 4.28, None),
        (-49.861, 1.78, 1.51823),
        (10.388, 3.21, 1.84665),
        (29.847, d10, None),  # 10
        (INF, 0.98, None),
        (19.138, 1.54, 1.74399),
        (100.285, d13, None),
        (17.34, 4.13, 1.62041),
        (263.633, 2.14, None),  # 15
        (-21.523, 7.47, 1.84665),
        (16.714, 0.56, None),
        (44.341, 2.51, 1.71299),
        (-21.006, 0.35, None),
        (15.743, 2.69, 1.755),  # 20
        (-896.575, d21, None),
        (INF, 5.0, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6320701B1/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
