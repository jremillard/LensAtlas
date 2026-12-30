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
    1: (0.18, 1.57, 0.23, 0.605748),
    2: (0.96, 0.79, 0.16, 0.671232),
    3: (1.44, 0.31, 0.23, 0.604759),
}


def rows(d5, d10, d13, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (5.724, 0.2, 1.80518),  # 1
        (3.095, 0.71, 1.51633),
        (-9.21, 0.02, None),
        (3.013, 0.37, 1.63854),
        (11.694, d5, None),  # 5
        (37.832, 0.11, 1.6968),
        (1.249, 0.34, None),
        (-1.592, 0.09, 1.49831),
        (1.612, 0.21, 1.84666),
        (4.836, d10, None),  # 10
        (INF, 0.28, None),
        (12.531, 0.18, 1.65844),
        (-3.442, d13, None),
        (1.419, 0.32, 1.65844),
        (-5.009, 0.03, None),  # 15
        (-2.802, 0.11, 1.7552),
        (2.602, 0.75, None),
        (6.791, 0.11, 1.80518),
        (1.709, 0.12, None),
        (4.441, 0.32, 1.60311),  # 20
        (-2.288, 0.02, None),
        (1.648, 0.44, 1.6968),
        (-7.174, 0.23, None),
        (INF, 0.63, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4802747A/example-3")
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
