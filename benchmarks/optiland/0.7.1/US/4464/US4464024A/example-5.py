"""Reproduction lens, 5 elements, 1 mm, f/3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.05  # no value depends on it
DISTANCE = 23.9616  # of the object

ROWS = [  # radius, thickness, index
    (0.38437, 0.083, 1.72),  # 1
    (-14.44521, 0.0321, None),
    (-0.81511, 0.0361, 1.72825),
    (0.42484, 0.0929, None),
    (-1.17706, 0.1169, 1.72),  # 5
    (-0.44139, 0.0053, None),
    (0.80858, 0.11, 1.713),
    (16.42664, 0.1347, None),
    (-2.17774, 0.0493, 1.57501),
    (1.10575, 0.530902, None),  # 10
    (INF, 0.1162, 1.51633),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4464024A/example-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
