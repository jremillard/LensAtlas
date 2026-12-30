"""Stabilised video zoom lens at its wide angle end, 8.8 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.44  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 1.0, 1.51633),  # 1
    (INF, 3.5, 1.4059),
    (INF, 1.0, 1.51633),
    (INF, 2.3, None),
    (131.05, 2.0, 1.80518),  # 5
    (41.287, 8.1, 1.60311),
    (-102.213, 0.15, None),
    (32.037, 4.5, 1.6968),
    (96.6, 1.597, None),
    (90.607, 1.0, 1.7725),  # 10
    (14.094, 3.86, None),
    (-17.7, 1.0, 1.735),
    (17.707, 3.2, 1.84666),
    (-320.118, 22.796, None),
    (-22.01, 1.0, 1.6968),  # 15
    (-280.077, 3.16, None),
    (63.7, 4.2, 1.713),
    (-25.615, 0.2, None),
    (-2809.374, 6.0, 1.51633),
    (INF, 4.8, None),  # 20
    (INF, 2.05, None),
    (40.769, 3.0, 1.744),
    (-65515.324, 2.86, None),
    (-17.799, 1.0, 1.84666),
    (-32.998, 0.15, None),  # 25
    (20.41, 3.9, 1.6968),
    (213.229, 8.63, None),
    (32.539, 1.1, 1.80518),
    (11.908, 2.7, None),
    (-48.824, 2.5, 1.51633),  # 30
    (-20.856, 0.15, None),
    (16.092, 4.2, 1.72151),
    (-114.18, 0.5, None),
    (INF, 0.75, 1.80518),
    (12.498, 8.25, 1.804),  # 35
    (INF, 3.0, None),
    (INF, 5.5, 1.51633),
    (INF, 1.28907, None),  # 38
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4927250A/table-1")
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
