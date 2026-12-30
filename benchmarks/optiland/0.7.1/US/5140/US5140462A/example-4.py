"""Telephoto lens, 14 elements, 300 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (93.881, 19.0, 1.43387),  # 1
    (-688.067, 1.2, None),
    (96.924, 18.7, 1.497),
    (-266.781, 0.07, None),
    (-265.227, 5.5, 1.7725),  # 5
    (240.777, 0.5, None),
    (63.621, 6.0, 1.56873),
    (50.598, 23.87, None),
    (5592.156, 6.0, 1.80518),
    (-216.984, 2.5, 1.56873),  # 10
    (144.703, 53.96, None),
    (-157.856, 5.0, 1.56732),
    (-54.913, 1.8, 1.874),
    (107.744, 5.0, 1.497),
    (-392.038, 1.79, None),  # 15
    (INF, 1.2, 1.51633),
    (INF, 1.5, 1.40586),
    (INF, 1.2, 1.51633),
    (INF, 3.2, None),
    (361.833, 4.2, 1.497),  # 20
    (-84.502, 1.57, None),
    (-48.693, 1.5, 1.69895),
    (87.185, 4.5, 1.762),
    (268.024, 22.06, None),
    (-659.817, 6.0, 1.8061),  # 25
    (-67.396, 0.1, None),
    (195.86, 4.0, 1.85026),
    (46308.43, 125.958672, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5140462A/example-4")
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
