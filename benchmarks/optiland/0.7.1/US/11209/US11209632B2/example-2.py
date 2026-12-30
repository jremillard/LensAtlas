"""Projection lens, 7 elements, 31.3 mm, f/2.2. Optiland 0.7.1.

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
    (-152.25, 3.85, 1.757),  # 1
    (-60.998, 4.5, None),
    (20.628, 5.68, 1.801),
    (366.91, 1.72, None),
    (-85.305, 4.61, 1.69895),  # 5
    (9.892, 2.96, None),
    (INF, 1.75, None),
    (-12.971, 4.5, 1.804),
    (-15.327, 9.8, None),
    (29.171, 4.7, 1.59522),  # 10
    (-32.14, 0.7, None),
    (65.122, 1.0, 1.7495),
    (15.29, 2.97, None),
    (21.553, 8.23, 1.59522),
    (-34.247, 3.69, None),  # 15
    (INF, 20.0, 1.58913),
    (INF, 6.0, None),
    (INF, 1.1, 1.51823),
    (INF, 3.95, None),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11209632B2/example-2")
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
