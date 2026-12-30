"""Stabilised video zoom lens at its wide angle end, 8.799 mm, f/1.4. Optiland 0.7.1.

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
    (INF, 6.0, 1.51633),
    (INF, 4.8, None),  # 20
    (INF, 2.05, None),
    (39.812, 3.0, 1.713),
    (-222.982, 2.86, None),
    (-18.753, 1.0, 1.84666),
    (-43.535, 0.15, None),  # 25
    (19.556, 3.9, 1.6968),
    (132.076, 8.63, None),
    (31.909, 1.1, 1.8061),
    (11.944, 2.7, None),
    (-38.121, 2.5, 1.53172),  # 30
    (-19.29, 0.15, None),
    (15.972, 4.2, 1.84666),
    (1335.197, 0.5, None),
    (INF, 0.75, 1.92286),
    (9.998, 8.25, 1.883),  # 35
    (-225.55, 3.0, None),
    (INF, 5.5, 1.51633),
    (INF, 1.623609, None),  # 38
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4927250A/table-2")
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
