"""Zoom lens, 12 elements, 1 to 5.63 mm, f/1.85 to 2.44. Optiland 0.7.1.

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
    1: (0.21, 0.7, 0.98, 0.69, 0.958163),
    2: (2.04, 0.44, 0.44, 0.47, 1.167989),
    3: (3.12, 0.29, 0.11, 0.88, 0.764777),
}


def rows(d5, d10, d11, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (10.28, 0.1529, 1.80518),  # 1
        (3.833, 0.5762, 1.51633),
        (-12.6757, 0.0235, None),
        (3.4193, 0.3881, 1.65844),
        (16.4603, d5, None),  # 5
        (4.9397, 0.087, 1.834),
        (0.8056, 0.2174, None),
        (-0.8892, 0.087, 1.51823),
        (1.3628, 0.25, 1.84666),
        (-4.0381, d10, None),  # 10
        (INF, d11, None),
        (5.286, 0.3152, 1.6968),
        (-1.8972, 0.0506, None),
        (-1.3783, 0.087, 1.80518),
        (-2.7818, 0.0163, None),  # 15
        (1.5297, 0.2065, 1.51633),
        (2.8053, d17, None),
        (3.9497, 0.087, 1.84666),
        (1.6801, 0.1304, None),
        (6.0234, 0.3261, 1.60311),  # 20
        (-2.1193, 0.0163, None),
        (2.0315, 0.3261, 1.51633),
        (INF, 0.5435, None),
        (INF, 0.6522, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-1")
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
