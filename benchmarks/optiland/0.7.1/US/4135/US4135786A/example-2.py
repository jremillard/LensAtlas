"""Zoom lens, 19 elements, 5.7 to 85 mm, f/1.4 to 1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21  # not given in the patent
EPD = 0.29  # no value depends on it

POSITIONS = {  # d8, d13, d15, d20, d35
    1: (0.7989, 23.1365, 45.0842, 1.9327, 7.582777),
    2: (27.9989, 6.9565, 21.9434, 14.0536, 7.582837),
    3: (35.8589, 5.8565, 2.9094, 26.3275, 7.583236),
}


def rows(d8, d13, d15, d20, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (-371.167, 2.0, 1.80518),  # 1
        (94.316, 1.44, None),
        (134.619, 7.25, 1.60311),
        (-203.77, 0.15, None),
        (76.372, 8.33, 1.60311),  # 5
        (-307.891, 0.15, None),
        (51.609, 5.72, 1.6968),
        (118.997, d8, None),
        (82.49, 1.0, 1.804),
        (16.416, 6.8, None),  # 10
        (-33.441, 0.8, 1.804),
        (20.124, 4.4, 1.92286),
        (262.115, d13, None),
        (-23.309, 2.34, 1.60311),
        (-31.24, d15, None),  # 15
        (-211.031, 4.77, 1.6968),
        (-38.698, 0.15, None),
        (47.444, 7.76, 1.6516),
        (-28.376, 0.8, 1.80518),
        (-74.181, d20, None),  # 20
        (-28.508, 1.0, 1.60311),
        (126.668, 1.5, None),
        (INF, 11.0, 1.63854),
        (INF, 5.5, None),
        (49.837, 3.0, 1.8061),  # 25
        (-53.168, 0.15, None),
        (12.6686, 4.3, 1.6516),
        (67.666, 1.93, None),
        (120.165, 0.7, 1.80518),
        (8.6197, 2.75, None),  # 30
        (INF, 10.5, 1.63854),
        (INF, 0.2, None),
        (14.781, 0.8, 1.7552),
        (10.1994, 2.5, 1.58913),
        (-56.1392, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4135786A/example-2")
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
