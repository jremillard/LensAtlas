"""Miniature camera lens, 7 elements, 5.7 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.29  # no value depends on it

ROWS = [  # radius, thickness, index
    (10.63, 1.97, 1.7234),  # 1
    (37.627, 0.1, None),
    (5.73, 1.81, 1.7292),
    (2.128, 1.31, None),
    (12.54, 2.4, 1.8503),  # 5
    (194.62, 0.1, None),
    (INF, 0.3, None),
    (-8.575, 0.7, 1.8081),
    (7.971, 2.38, 1.5952),
    (-3.9, 0.1, None),  # 10
    (-18.64, 1.05, 1.804),
    (-7.35, 0.1, None),
    (10.452, 1.19, 1.72),
    (42.934, 5.53, None),
    (INF, 0.4, 1.5163),  # 15
    (INF, 0.15, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10025064B2/table-1")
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
