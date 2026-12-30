"""Telephoto lens, 13 elements, 300 mm, f/4.6. Optiland 0.7.1.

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
    (150.817, 9.52, 1.497),  # 1
    (-243.416, 0.3, None),
    (52.898, 13.06, 1.43387),
    (666.583, 1.18, None),
    (-2219.802, 3.7, 1.834),  # 5
    (161.966, 28.07, None),
    (169.331, 7.21, 1.80518),
    (-54.247, 2.8, 1.72047),
    (42.934, 5.73, None),
    (-99.513, 2.2, 1.7725),  # 10
    (49.976, 4.17, 1.7552),
    (156.119, 4.0, None),
    (85.095, 6.0, 1.51633),
    (-67.519, 0.1, None),
    (66.155, 7.84, 1.54869),  # 15
    (-45.986, 2.2, 1.80518),
    (-786.383, 8.04, None),
    (-202.454, 2.96, 1.48749),
    (-89.236, 16.01, None),
    (-87.569, 2.1, 1.804),  # 20
    (64.485, 15.23, None),
    (81.82, 3.7, 1.80518),
    (2118.245, 84.839473, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5121978A/example-2")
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
