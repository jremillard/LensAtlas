"""Zoom lens, 12 elements, 1 to 2.85 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d25
    1: (0.23, 1.29, 0.18, 0.676216),
    2: (0.86, 0.66, 0.1, 0.75567),
    3: (1.24, 0.27, 0.18, 0.681406),
}


def rows(d5, d10, d13, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (5.886, 0.14, 1.80518),  # 1
        (2.656, 0.52, 1.51633),
        (-8.162, 0.02, None),
        (2.414, 0.33, 1.63854),
        (17.703, d5, None),  # 5
        (-17.886, 0.1, 1.6968),
        (1.027, 0.25, None),
        (-1.308, 0.08, 1.49831),
        (1.335, 0.21, 1.84666),
        (4.873, d10, None),  # 10
        (INF, 0.26, None),
        (7.497, 0.2, 1.65844),
        (-3.191, d13, None),
        (1.505, 0.31, 1.65844),
        (-5.828, 0.03, None),  # 15
        (-3.033, 0.1, 1.7552),
        (3.139, 0.94, None),
        (9.701, 0.1, 1.80518),
        (1.657, 0.09, None),
        (3.249, 0.31, 1.60311),  # 20
        (-2.52, 0.02, None),
        (1.495, 0.38, 1.6968),
        (-12.295, 0.21, None),
        (INF, 0.57, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4802747A/example-2")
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
