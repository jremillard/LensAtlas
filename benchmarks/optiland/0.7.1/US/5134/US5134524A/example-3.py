"""Zoom lens, 12 elements, 1 to 5.63 mm, f/1.94 to 2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d25
    1: (0.09, 1.27, 0.24, 0.7, 0.89213),
    2: (1.89, 0.16, 0.58, 0.5, 1.081349),
    3: (2.94, 0.15, 0.14, 0.97, 0.619868),
}


def rows(d5, d10, d11, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (9.0952, 0.1413, 1.80518),  # 1
        (3.7347, 0.5326, 1.51633),
        (-13.0473, 0.0217, None),
        (3.0669, 0.3587, 1.65844),
        (10.6658, d5, None),  # 5
        (3.5481, 0.087, 1.834),
        (0.7775, 0.2604, None),
        (-0.9545, 0.087, 1.51742),
        (1.3083, 0.25, 1.84666),
        (-5.9512, d10, None),  # 10
        (INF, d11, None),
        (4.4207, 0.3152, 1.6968),
        (-1.945, 0.0796, None),
        (-1.3663, 0.087, 1.80518),
        (-2.7804, 0.0163, None),  # 15
        (1.5491, 0.2065, 1.51633),
        (2.8253, d17, None),
        (3.7821, 0.087, 1.84666),
        (1.6754, 0.0834, None),
        (5.7695, 0.2717, 1.62299),  # 20
        (-2.1706, 0.0163, None),
        (1.9265, 0.2609, 1.51633),
        (INF, 0.5435, None),
        (INF, 0.6522, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
