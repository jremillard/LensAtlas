"""Projection lens, 7 elements, 1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.9059, 0.2244, 1.80401),  # 1
    (INF, 0.6778, None),
    (2.035, 0.2253, 1.92287),
    (INF, 0.0352, None),
    (-17.7511, 0.0901, 1.83481),  # 5
    (0.6012, 0.8617, None),
    (INF, 0.5814, None),
    (-3.8546, 0.1451, 1.92287),
    (5.3704, 0.0334, None),
    (INF, 0.3362, 1.51633),  # 10
    (-1.2817, 0.0297, None),
    (6.1834, 0.3804, 1.51633),
    (-1.7579, 0.0279, None),
    (2.7697, 0.3155, 1.58913),
    (-5.3382, 0.3065, None),  # 15
    (INF, 1.7577, 1.63854),
    (INF, 0.491, None),
    (INF, 0.0992, 1.51633),
    (INF, 0.064, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10310239B2/example-2")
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
