"""Zoom lens, 16 elements, 1 to 11.41 mm, f/1.4 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d31
    1: (0.111, 4.199, 0.365, 1.580326),
    2: (2.639, 1.707, 1.351, 1.581275),
    3: (4.469, 0.087, 2.065, 1.575471),
}


def rows(d5, d10, d17, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (17.02, 0.28, 1.80518),  # 1
        (5.86, 1.09, 1.60311),
        (-13.48, 0.01, None),
        (4.8, 0.62, 1.60311),
        (9.74, d5, None),  # 5
        (121.15, 0.11, 1.7725),
        (1.85, 0.49, None),
        (-2.1, 0.1, 1.6968),
        (2.6, 0.43, 1.84666),
        (-27.62, d10, None),  # 10
        (60.69, 0.24, 1.69895),
        (-6.12, 0.01, None),
        (11.65, 0.32, 1.7725),
        (-7.82, 0.01, None),
        (4.21, 0.49, 1.6516),  # 15
        (-3.46, 0.15, 1.84666),
        (-12.58, d17, None),
        (INF, 0.24, None),
        (-2.07, 0.13, 1.8061),
        (17.7, 0.39, None),  # 20
        (6.49, 0.43, 1.60311),
        (-2.29, 0.15, None),
        (-43.98, 0.12, 1.80518),
        (1.52, 0.29, None),
        (-3.93, 0.1, 1.53256),  # 25
        (1.94, 0.39, 1.6393),
        (-2.57, 0.01, None),
        (2.82, 0.34, 1.60311),
        (-2.98, 0.2, None),
        (INF, 0.59, 1.51633),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4687303A/table-1")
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
