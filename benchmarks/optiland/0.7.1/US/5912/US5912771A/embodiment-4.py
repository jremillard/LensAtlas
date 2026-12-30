"""Zoom lens, 9 elements, 4.61 to 13.2 mm, f/2.4 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d8, d9, d18, d20
    1: (1.76, 8.24, 6.3, 1.3, -0.005376),
    2: (6.14, 3.86, 4.52, 3.08, -0.007307),
    3: (7.91, 2.09, 1.51, 6.09, -0.003819),
}


def rows(d2, d8, d9, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (17.093, 3.02, 1.48749),  # 1
        (1100.0, d2, None),
        (19.175, 1.0, 1.804),
        (4.194, 2.04, None),
        (-14.266, 0.9, 1.7725),  # 5
        (63.482, 0.1, None),
        (9.1, 1.57, 1.84666),
        (26.36, d8, None),
        (INF, d9, None),
        (11.05, 1.83, 1.804),  # 10
        (-22.8, 0.1, None),
        (7.547, 2.74, 1.51633),
        (-7.547, 1.0, 1.84666),
        (99.02, 1.82, None),
        (18.39, 1.0, 1.80518),  # 15
        (4.0, 1.48, None),
        (6.818, 2.12, 1.74077),
        (-31.3, d18, None),
        (INF, 3.14, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5912771A/embodiment-4")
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
