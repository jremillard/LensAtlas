"""Projection lens, 7 elements, 1 mm, f/2.34. Optiland 0.7.1.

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
    (4.5624, 0.206, 1.804),  # 1
    (-55.4302, 0.5163, None),
    (1.6761, 0.1985, 1.92287),
    (6.9088, 0.0405, None),
    (INF, 0.0824, 1.804),  # 5
    (0.5592, 0.7743, None),
    (INF, 0.4501, None),
    (-2.7458, 0.1251, 1.92287),
    (5.0818, 0.0423, None),
    (-6.7441, 0.3021, 1.51633),  # 10
    (-1.1212, 0.0314, None),
    (6.0229, 0.3917, 1.51633),
    (-1.4497, 0.0247, None),
    (2.3799, 0.2925, 1.58913),
    (-4.4021, 0.2883, None),  # 15
    (INF, 1.6064, 1.63854),
    (INF, 0.4487, None),
    (INF, 0.0906, 1.51633),
    (INF, 0.058, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10310239B2/example-3")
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
