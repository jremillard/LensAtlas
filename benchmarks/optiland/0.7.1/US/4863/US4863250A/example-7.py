"""Laser scanning lens, 7 elements, 750.7 mm, f/50. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-108.692, 19.2, 1.50977),  # 1
    (-3306.621, 6.8, None),
    (-601.838, 33.47, 1.48749),
    (-172.232, 2.0, None),
    (3551.572, 27.79, 1.8044),  # 5
    (-226.013, 70.98, None),
    (-220.019, 12.0, 1.80518),
    (-5930.015, 26.78, None),
    (-5458.181, 34.36, 1.72916),
    (-364.192, 695.12, None),  # 10
    (INF, 60.9, 1.51633),
    (-1279.349, 8.0, None),
    (1279.349, 60.9, 1.51633),
    (INF, 181.0897, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4863250A/example-7")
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
