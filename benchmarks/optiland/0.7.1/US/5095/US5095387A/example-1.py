"""Zoom lens, 16 elements, 1 to 14.25 mm, f/1.4 to 2.4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d32
    1: (0.19, 6.88, 0.31, 0.832739),
    2: (5.66, 0.34, 1.38, 0.830046),
    3: (6.5, 0.77, 0.11, 0.841261),
}


def rows(d5, d10, d13, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (21.281, 0.318, 1.80518),  # 1
        (7.5, 1.09, 1.62299),
        (-22.338, 0.022, None),
        (6.806, 0.511, 1.6968),
        (17.451, d5, None),  # 5
        (21.6, 0.147, 1.834),
        (2.143, 0.525, None),
        (-2.507, 0.113, 1.71299),
        (2.507, 0.42, 1.84666),
        (-13.951, d10, None),  # 10
        (-4.723, 0.136, 1.71999),
        (5.239, 0.34, 1.74077),
        (-57.456, d13, None),
        (417.579, 0.306, 1.60311),
        (-6.719, 0.017, None),  # 15
        (-751.176, 0.397, 1.60311),
        (-4.779, 0.113, None),
        (INF, 0.227, None),
        (4.419, 0.659, 1.60311),
        (-6.396, 0.096, None),  # 20
        (-4.374, 0.17, 1.80518),
        (8.803, 0.017, None),
        (2.575, 0.625, 1.63854),
        (26.985, 1.819, None),
        (-9.851, 0.102, 1.834),  # 25
        (1.816, 0.141, None),
        (9.552, 0.295, 1.51633),
        (-2.76, 0.017, None),
        (1.92, 0.386, 1.57845),
        (-15.005, 0.568, None),  # 30
        (INF, 0.681, 1.51633),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5095387A/example-1")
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
