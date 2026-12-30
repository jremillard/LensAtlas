"""Projection lens, 9 elements, 13.59 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.68  # no value depends on it
DISTANCE = 1315.0  # of the object

ROWS = [  # radius, thickness, index
    (53.54, 3.0, 1.7847),  # 1
    (-101.8, 0.1, None),
    (-143.47, 1.6, 1.74443),
    (27.352, 38.9, None),
    (87.082, 2.0, 1.713),  # 5
    (17.1, 69.0, None),
    (-150.0, 7.8, 1.62041),
    (-42.712, 9.3, None),
    (-173.3, 3.7, 1.717),
    (49.1, 10.2, 1.50032),  # 10
    (-66.196, 10.6, None),
    (247.142, 6.5, 1.50032),
    (-37.074, 2.2, 1.7495),
    (-204.653, 1.6, None),
    (57.9, 5.3, 1.62374),  # 15
    (-180.684, 73.06, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4426136A/example-1")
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
