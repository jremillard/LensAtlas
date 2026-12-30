"""Projection lens, 11 elements, 25.09 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (72.79, 15.99, 1.51633),  # 1
    (-3217.3, 0.2, None),
    (43.77, 3.2, 1.60311),
    (26.2, 15.73, None),
    (-83.17, 2.5, 1.60311),  # 5
    (30.55, 8.46, None),
    (769.54, 4.96, 1.51633),
    (-76.21, 8.46, None),
    (-63.48, 2.0, 1.60311),
    (30.55, 8.25, None),  # 10
    (192.19, 7.38, 1.84666),
    (-56.72, 20.05, None),
    (-38.4, 9.21, 1.51633),
    (-30.39, 0.18, None),
    (-169.63, 2.5, 1.84666),  # 15
    (49.37, 12.03, 1.60311),
    (-68.72, 0.2, None),
    (98.74, 7.54, 1.60311),
    (-98.74, 15.0, None),
    (INF, 58.93, None),  # 20
    (32.28, 8.0, 1.51633),
    (INF, 10.034644, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969875A/example-4")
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
