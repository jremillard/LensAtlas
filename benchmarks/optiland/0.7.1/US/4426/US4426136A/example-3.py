"""Projection lens, 7 elements, 21.02 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1015.55  # of the object

ROWS = [  # radius, thickness, index
    (49.68, 3.5, 1.7847),  # 1
    (-197.026, 0.7, None),
    (485.158, 2.1, 1.77279),
    (23.55, 14.7, None),
    (33.97, 2.7, 1.67025),  # 5
    (15.75, 59.8, None),
    (-85.15, 5.0, 1.6228),
    (-34.63, 8.3, None),
    (500.0, 3.1, 1.75692),
    (34.24, 6.5, 1.50032),  # 10
    (-67.459, 10.7, None),
    (38.0, 3.6, 1.62041),
    (167.537, 63.76, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4426136A/example-3")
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
