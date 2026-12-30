"""Projection lens, 6 elements, 32.8 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (39.321, 10.0, 1.67003),  # 1
    (-140.8, 10.01, None),
    (INF, 0.8, None),
    (-20.186, 0.9, 1.5927),
    (16.805, 2.33, None),  # 5
    (-17.189, 8.88, 1.804),
    (-20.28, 0.41, None),
    (33.526, 5.56, 1.497),
    (-30.349, 5.46, None),
    (25.048, 3.87, 1.80518),  # 10
    (16.965, 5.03, None),
    (25.663, 10.0, 1.497),
    (-34.04, 1.48, None),
    (INF, 20.0, 1.58913),
    (INF, 6.0, None),  # 15
    (INF, 1.1, 1.51823),
    (INF, 3.95, None),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11209632B2/example-7")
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
