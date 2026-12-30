"""Projection lens, 8 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.999, 0.25, 1.902),  # 1
    (67.474, 0.38, None),
    (1.963, 0.19, 1.497),
    (0.514, 1.24, None),
    (-0.679, 0.09, 1.902),  # 5
    (2.278, 0.26, 1.816),
    (-0.781, 0.02, None),
    (-4.968, 0.13, 1.882),
    (-1.575, 0.02, None),
    (3.74, 0.15, 1.8348),  # 10
    (-7.891, 1.42, None),
    (-7.194, 0.2, 1.7292),
    (-2.348, 0.02, None),
    (-21.581, 0.21, 1.882),
    (-2.583, 0.02, None),  # 15
    (INF, 0.32, 1.5163),
    (INF, 0.05, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9753261B2/example-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
