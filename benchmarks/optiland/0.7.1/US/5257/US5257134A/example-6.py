"""Zoom lens, 12 elements, 106.8 to 202.92 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d24
    1: (1.72, 31.01, 197.328596),
    2: (11.85, 18.55, 199.677453),
    3: (17.5, 3.39, 209.199216),
}


def rows(d5, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (127.52, 3.0, 1.80518),  # 1
        (61.21, 8.09, 1.51633),
        (-341.36, 0.2, None),
        (54.33, 6.5, 1.51633),
        (1355.13, d5, None),  # 5
        (536.64, 1.8, 1.6968),
        (31.0, 5.5, None),
        (-127.56, 1.6, 1.6968),
        (62.5, 1.04, None),
        (50.24, 4.86, 1.84666),  # 10
        (-814.75, 6.34, None),
        (-55.6, 1.8, 1.6968),
        (-164.52, d13, None),
        (INF, 1.0, None),
        (157.91, 6.24, 1.51633),  # 15
        (-109.09, 4.69, None),
        (-40.36, 2.0, 1.834),
        (-48.53, 26.9, None),
        (-187.9, 2.7, 1.84666),
        (327.82, 1.54, None),  # 20
        (-2060.37, 8.58, 1.51633),
        (-59.27, 0.2, None),
        (203.82, 7.57, 1.51633),
        (-132.46, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257134A/example-6")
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
