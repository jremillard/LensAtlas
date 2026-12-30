"""Zoom lens, 8 elements, 100 to 173.85 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (89.05, 104.358513),
    2: (29.79, 126.98292),
    3: (2.53, 145.078733),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (115.208, 5.13, 1.60311),  # 1
        (56.68, 22.72, None),
        (-292.025, 4.36, 1.66892),
        (284.295, 2.28, None),
        (94.875, 9.5, 1.6668),  # 5
        (270.102, d6, None),
        (127.162, 7.12, 1.6968),
        (-1416.24, 0.26, None),
        (62.791, 8.53, 1.6968),
        (193.695, 5.74, None),  # 10
        (74.598, 8.02, 1.60311),
        (108.236, 2.72, None),
        (1246.1, 8.05, 1.80518),
        (44.149, 15.87, None),
        (234.386, 8.64, 1.63636),  # 15
        (-128.867, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4370031A/example-4")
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
