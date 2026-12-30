"""Projection lens, 9 elements, 62.7 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-101.066, 3.0, 1.60311),  # 1
    (63.974, 6.0, None),
    (85.747, 11.25, 1.60311),
    (-85.748, 35.0, None),
    (INF, 15.0, None),  # 5
    (59.414, 8.25, 1.7859),
    (1409.977, 0.2, None),
    (85.758, 6.65, 1.71299),
    (2093.315, 8.22, None),
    (-229.344, 2.0, 1.80518),  # 10
    (42.141, 12.31, None),
    (-27.829, 2.0, 1.69895),
    (-514.065, 1.19, None),
    (-167.773, 11.4, 1.7725),
    (-38.48, 0.2, None),  # 15
    (5258.723, 7.55, 1.7725),
    (-89.605, 0.2, None),
    (92.583, 7.9, 1.7725),
    (INF, 5.1, None),
    (INF, 59.2, 1.51633),  # 20
    (INF, 0.018243, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5552938A/embodiment-3")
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
