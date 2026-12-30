"""Miniature camera lens, 7 elements, 5.51 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.28  # no value depends on it

ROWS = [  # radius, thickness, index
    (26.041, 1.9, 1.6655),  # 1
    (-472.01, 1.03, None),
    (5.495, 2.23, 1.744),
    (2.185, 1.33, None),
    (12.444, 2.14, 1.7542),  # 5
    (-50.0, 0.2, None),
    (INF, 0.35, None),
    (-5.939, 0.87, 1.7552),
    (6.493, 1.91, 1.6204),
    (-3.965, 0.2, None),  # 10
    (187.746, 1.56, 1.6204),
    (-7.226, 0.2, None),
    (10.787, 1.37, 1.6204),
    (50.0, 5.16, None),
    (INF, 0.4, 1.5163),  # 15
    (INF, 0.15, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10025064B2/table-4")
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
