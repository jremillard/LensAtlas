"""Projection lens, 8 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.987, 0.26, 1.8),  # 1
    (18.606, 0.05, None),
    (1.353, 0.17, 1.4875),
    (0.46, 0.83, None),
    (-0.377, 0.08, 1.699),  # 5
    (13.421, 0.01, None),
    (-3.419, 0.16, 1.6204),
    (-0.551, 0.01, None),
    (-2.574, 0.15, 1.6204),
    (-0.642, 0.01, None),  # 10
    (4.214, 0.14, 1.6204),
    (-2.439, 1.2, None),
    (-8.041, 0.18, 1.713),
    (-1.908, 0.01, None),
    (-48.247, 0.19, 1.713),  # 15
    (-2.051, 0.04, None),
    (INF, 0.29, 1.5163),
    (INF, 0.05, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9753261B2/example-4")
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
