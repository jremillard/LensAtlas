"""Zoom lens, 13 elements, 102.5 to 390.3 mm, f/4.6 to 6.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d19, d24
    1: (4.0, 58.602, 30.41, 37.276542),
    2: (43.258, 30.789, 18.966, 66.49666),
    3: (88.212, 3.801, 0.999, 102.376893),
}


def rows(d5, d9, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (142.71, 3.296, 1.7495),  # 1
        (84.932, 8.3, 1.4931),
        (-494.257, 0.2, None),
        (102.571, 4.7, 1.4931),
        (355.074, d5, None),  # 5
        (-97.704, 1.4, 1.713),
        (60.846, 5.167, None),
        (79.186, 2.0, 1.7552),
        (-1716.767, d9, None),
        (878.472, 2.41, 1.5168),  # 10
        (-109.926, 1.536, None),
        (-148.68, 1.48, 1.80741),
        (59.466, 2.785, None),
        (145.246, 2.589, 1.48749),
        (-96.642, 0.1, None),  # 15
        (82.48, 2.901, 1.48749),
        (-132.272, 0.1, None),
        (51.542, 3.75, 1.48749),
        (-104.191, d19, None),
        (76.034, 1.4, 1.7545),  # 20
        (30.217, 3.599, None),
        (-108.973, 4.09, 1.67339),
        (-22.122, 1.5, 1.713),
        (480.277, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633759A/table-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
