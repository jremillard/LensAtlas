"""Projection lens, 7 elements, 1 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.05  # no value depends on it
DISTANCE = 8.128027  # of the object

ROWS = [  # radius, thickness, index
    (0.3957, 0.1939, 1.72),  # 1
    (2.4014, 0.1921, None),
    (-0.3159, 0.0303, 1.80518),
    (0.5107, 0.0846, None),
    (-1.0159, 0.0546, 1.60311),  # 5
    (-0.4331, 0.0037, None),
    (2.5196, 0.1745, 1.757),
    (-0.5692, 0.0037, None),
    (-0.6627, 0.1387, 1.697),
    (-0.4418, 0.1477, 1.72825),  # 10
    (-0.5971, 0.0856, None),
    (0.71, 0.1196, 1.7725),
    (0.7761, 0.43431, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4441792A/example-16")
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
out["m"] = abs(magnification(lens))
print(json.dumps(out))
