"""Projection lens, 8 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.438, 0.21, 1.902),  # 1
    (13.638, 0.1, None),
    (1.566, 0.18, 1.5378),
    (0.489, 1.02, None),
    (-0.616, 0.16, 1.7618),  # 5
    (2.496, 0.01, None),
    (4.208, 0.19, 1.816),
    (-0.943, 0.02, None),
    (-2.951, 0.15, 1.618),
    (-1.037, 0.02, None),  # 10
    (15.519, 0.16, 1.7292),
    (-1.702, 1.4, None),
    (-10.268, 0.19, 1.7292),
    (-2.538, 0.02, None),
    (51.34, 0.2, 1.9027),  # 15
    (-3.022, 0.04, None),
    (INF, 0.31, 1.5163),
    (INF, 0.05, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9753261B2/example-2")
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
