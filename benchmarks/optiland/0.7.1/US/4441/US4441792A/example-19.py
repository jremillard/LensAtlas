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
DISTANCE = 8.119364  # of the object

ROWS = [  # radius, thickness, index
    (0.3092, 0.1798, 1.72),  # 1
    (-1.3737, 0.0857, None),
    (-0.2973, 0.085, 1.80518),
    (0.3564, 0.1288, None),
    (-0.5992, 0.0897, 1.60311),  # 5
    (-0.6701, 0.0037, None),
    (2.6866, 0.138, 1.757),
    (-0.6575, 0.0037, None),
    (-2.5082, 0.0833, 1.697),
    (-3.5115, 0.101, 1.72825),  # 10
    (-11.326, 0.089, None),
    (0.5951, 0.0767, 1.7725),
    (2.425, 0.341287, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4441792A/example-19")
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
