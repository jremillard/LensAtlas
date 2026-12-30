"""Projection lens for three liquid crystal panels, with a prism behind it. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.049  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.44, 0.025, 1.80518),  # 1
    (-1.25, 0.143, None),
    (-1.01, 0.044, 1.7495),
    (1.01, 0.219, None),
    (-0.38, 0.04, 1.80518),  # 5
    (-2.89, 0.203, 1.60311),
    (-0.47, 0.006, None),
    (-3.56, 0.199, 1.51633),
    (-0.75, 0.006, None),
    (-38.7, 0.207, 1.51633),  # 10
    (-1.01, 0.006, None),
    (2.28, 0.178, 1.51633),
    (-2.28, 0.087, None),
    (-1.5, 1.05, 1.51633),
    (INF, 0.3451278, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4981352A/table-1")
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
