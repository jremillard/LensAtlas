"""Reproduction lens, 6 elements, 43 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (17.768, 6.893, 1.816),  # 1
    (74.088, 1.804, 1.84666),
    (30.672, 0.5, None),
    (12.338, 1.785, 1.84666),
    (9.418, 3.897, None),  # 5
    (INF, 6.347, None),
    (-8.184, 1.693, 1.84666),
    (-10.303, 0.5, None),
    (-66.608, 2.191, 1.84666),
    (338.658, 5.676, 1.816),  # 10
    (-19.649, 27.811, None),
    (INF, 0.7, 1.51633),
    (INF, 1.261075, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5040884A/embodiment-4")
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
