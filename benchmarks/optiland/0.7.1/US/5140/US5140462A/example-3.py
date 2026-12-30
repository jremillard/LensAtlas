"""Telephoto lens, 15 elements, 300 mm, f/2.8. Optiland 0.7.1.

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
    (101.64, 19.43, 1.43387),  # 1
    (-509.25, 1.23, None),
    (91.48, 19.13, 1.497),
    (-261.73, 0.05, None),
    (-261.27, 5.63, 1.7725),  # 5
    (289.64, 0.51, None),
    (56.21, 6.14, 1.56873),
    (44.83, 45.4, None),
    (-217.18, 6.14, 1.80518),
    (-67.33, 2.56, 1.6134),  # 10
    (73.09, 31.68, None),
    (-705.27, 5.83, 1.62374),
    (-54.07, 1.84, 1.804),
    (453.26, 1.53, None),
    (INF, 1.02, 1.51633),  # 15
    (86.943, 0.01, 1.4059),
    (86.943, 3.58, 1.51633),
    (INF, 2.35, None),
    (172.81, 4.3, 1.497),
    (-91.97, 1.53, None),  # 20
    (-51.59, 2.05, 1.92286),
    (-685.33, 17.07, None),
    (-218.21, 5.11, 1.72342),
    (-57.44, 0.1, None),
    (242.37, 5.83, 1.80518),  # 25
    (-316.54, 117.562914, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5140462A/example-3")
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
