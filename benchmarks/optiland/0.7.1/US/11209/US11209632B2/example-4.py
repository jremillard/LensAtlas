"""Projection lens, 7 elements, 32.3 mm, f/2.2. Optiland 0.7.1.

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
    (-286.53, 4.9, 1.51633),  # 1
    (-45.705, 0.5, None),
    (19.15, 4.6, 1.717),
    (136.16, 1.48, None),
    (-210.0, 5.16, 1.57501),  # 5
    (9.225, 3.81, None),
    (INF, 2.23, None),
    (-11.9, 8.24, 1.8061),
    (-17.92, 3.56, None),
    (30.15, 5.82, 1.497),  # 10
    (-30.15, 0.79, None),
    (33.64, 2.45, 1.71736),
    (15.799, 4.48, None),
    (23.414, 11.0, 1.497),
    (-34.36, 1.48, None),  # 15
    (INF, 20.0, 1.58913),
    (INF, 6.0, None),
    (INF, 1.1, 1.51823),
    (INF, 3.95, None),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11209632B2/example-4")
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
