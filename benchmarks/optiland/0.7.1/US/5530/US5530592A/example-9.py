"""Zoom lens, 14 elements, 1 to 12.65 mm, f/1.6 to 1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d20, d30
    1: (0.31, 6.38, 1.84, 0.9714621),
    2: (3.95, 1.96, 1.77, 1.841634),
    3: (6.37, 0.33, 1.84, 0.9673651),
}


def rows(d6, d12, d20, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (35.931, 0.391, 1.80518),  # 1
        (8.393, 0.342, None),
        (12.05, 1.239, 1.6968),
        (-36.035, 0.043, None),
        (6.37, 1.043, 1.6968),  # 5
        (58.643, d6, None),
        (9.634, 0.173, 1.883),
        (1.857, 0.844, None),
        (-3.185, 0.152, 1.6968),
        (3.14, 0.217, None),  # 10
        (3.696, 0.5, 1.84666),
        (-21.979, d12, None),
        (INF, 0.326, None),
        (-31.104, 0.152, 1.60311),
        (4.653, 0.264, None),  # 15
        (-9.342, 0.434, 1.60342),
        (-4.592, 0.652, None),
        (4.592, 0.239, 1.60342),
        (-2.721, 0.195, 1.7859),
        (-51.472, d20, None),  # 20
        (47.709, 0.652, 1.51633),
        (-4.925, 0.032, None),
        (11.157, 0.195, 1.80518),
        (2.984, 1.13, 1.48749),
        (-23.396, 0.032, None),  # 25
        (5.008, 0.739, 1.48749),
        (-15.87, 0.869, None),
        (INF, 0.543, 1.51633),
        (INF, 4.347, 1.60342),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530592A/example-9")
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
