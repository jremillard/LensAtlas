"""Telephoto lens, 12 elements, 300 mm, f/2.8. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (102.94, 19.43, 1.43387),  # 1
    (-478.84, 1.23, None),
    (95.65, 19.13, 1.497),
    (-261.16, 0.07, None),
    (-259.44, 5.63, 1.7859),  # 5
    (315.96, 0.51, None),
    (57.52, 6.14, 1.60342),
    (46.9, 40.32, None),
    (-265.67, 6.14, 1.80518),
    (-74.81, 2.56, 1.6134),  # 10
    (85.57, 29.12, None),
    (615.62, 5.83, 1.5927),
    (-57.12, 1.84, 1.804),
    (199.96, 6.73, None),
    (197.19, 4.3, 1.497),  # 15
    (-125.85, 2.79, None),
    (-45.39, 1.53, 1.6398),
    (-1058.69, 13.53, None),
    (-163.69, 5.11, 1.6935),
    (-51.78, 0.1, None),  # 20
    (205.04, 4.09, 1.618),
    (-313.2, 120.150229, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4907868A/example-4")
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
