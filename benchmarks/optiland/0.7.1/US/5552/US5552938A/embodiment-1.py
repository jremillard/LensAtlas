"""Projection lens, 9 elements, 71.6 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (128.592, 3.0, 1.60311),  # 1
    (45.749, 7.0, None),
    (71.25, 10.0, 1.60311),
    (6463.902, 10.0, None),
    (INF, 18.0, 1.51633),  # 5
    (INF, 18.0, 1.51633),
    (INF, 5.0, None),
    (73.63, 8.25, 1.7725),
    (-163.325, 0.2, None),
    (81.054, 7.63, 1.7725),  # 10
    (-634.459, 4.31, None),
    (-169.412, 2.0, 1.80518),
    (44.566, 12.42, None),
    (-32.515, 2.0, 1.64769),
    (311.588, 6.28, None),  # 15
    (-69.886, 8.31, 1.7725),
    (-36.806, 0.2, None),
    (-3524.918, 4.21, 1.7725),
    (-189.899, 0.2, None),
    (83.234, 10.11, 1.7725),  # 20
    (-306.672, 4.99, None),
    (INF, 56.0, 1.51633),
    (INF, 1.954666, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5552938A/embodiment-1")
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
