"""Projection lens, 7 elements, 100 mm, f/7. Optiland 0.7.1.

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
    (224.972, 2.5, 1.80518),  # 1
    (-224.972, 23.45, None),
    (-639.92, 3.12, 1.65844),
    (103.737, 10.62, None),
    (-26.55, 3.75, 1.80518),  # 5
    (-168.469, 17.71, 1.51633),
    (-38.433, 0.62, None),
    (-121.11, 13.56, 1.51633),
    (-60.812, 0.62, None),
    (-826.647, 18.37, 1.51633),  # 10
    (-88.124, 0.62, None),
    (256.218, 15.69, 1.51633),
    (-256.218, 121.6782, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4913540A/example-1")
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
