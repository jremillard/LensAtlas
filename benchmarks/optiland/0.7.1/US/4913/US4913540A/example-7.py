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
    (286.182, 2.5, 1.80518),  # 1
    (-212.218, 31.19, None),
    (-66.293, 2.5, 1.76182),
    (328.434, 9.65, None),
    (-37.943, 3.12, 1.80518),  # 5
    (-83.677, 15.41, 1.713),
    (-46.176, 0.62, None),
    (-321.392, 17.59, 1.51633),
    (-69.304, 0.62, None),
    (909.84, 16.38, 1.51633),  # 10
    (-140.089, 0.62, None),
    (159.967, 14.0, 1.51633),
    (1264.198, 106.6499, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4913540A/example-7")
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
