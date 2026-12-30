"""Projection lens, 7 elements, 30.3 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-2027.0, 5.0, 1.651),  # 1
    (-47.351, 0.7, None),
    (19.491, 4.72, 1.717),
    (196.54, 1.33, None),
    (-79.515, 7.58, 1.70154),  # 5
    (9.101, 2.74, None),
    (INF, 1.8, None),
    (-13.63, 6.84, 1.804),
    (-20.509, 1.45, None),
    (28.4, 5.0, 1.59522),  # 10
    (-28.4, 0.3, None),
    (49.136, 0.9, 1.71736),
    (16.381, 1.68, None),
    (24.371, 8.06, 1.59522),
    (-28.474, 1.39, None),  # 15
    (INF, 20.0, 1.58913),
    (INF, 6.0, None),
    (INF, 1.1, 1.51823),
    (INF, 3.95, None),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11209632B2/example-3")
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
