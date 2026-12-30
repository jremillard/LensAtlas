"""Zoom lens, 7 elements, 8.15 to 23.5 mm, f/2.8 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.41  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (13.61, 6.44, -0.005985),
    2: (6.51, 11.29, -0.011063),
    3: (2.5, 19.18, -0.013735),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (12.434, 0.8, 1.7725),  # 1
        (6.091, 2.15, None),
        (85.45, 0.8, 1.72),
        (12.163, 0.62, None),
        (8.212, 1.64, 1.80518),  # 5
        (12.642, d6, None),
        (10.079, 2.06, 1.51633),
        (-32.236, 0.1, None),
        (6.784, 2.88, 1.6583),
        (-9.649, 2.68, 1.834),  # 10
        (4.57, 1.16, None),
        (9.401, 1.75, 1.7),
        (-73.048, d13, None),
        (INF, 5.0, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155629A/example-3")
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
