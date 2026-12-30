"""Zoom lens for document scanners, 8 elements, 36.529 to 52.057 mm, f/5.03 to 6.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (19.898, 11.968, 16.454),
    2: (2.279, 7.66, 38.377),
}


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-1605.856, 2.5, 1.834),  # 1
        (32.222, 6.53, None),
        (32.095, 3.21, 1.84666),
        (59.983, d4, None),
        (35.463, 3.16, 1.6968),  # 5
        (-122.786, 0.2, None),
        (19.47, 3.58, 1.60311),
        (47.777, 1.0, None),
        (-92.035, 6.47, 1.69895),
        (17.159, 1.54, None),  # 10
        (INF, 2.37, None),
        (23.6, 6.41, 1.48749),
        (-36.917, d13, None),
        (-109.559, 3.55, 1.69895),
        (-56.19, 3.45, None),  # 15
        (-14.456, 4.04, 1.51633),
        (-38.523, 0.0, None),
        (INF, 0.7, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7224498B2/example-3")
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
print(json.dumps(out))
