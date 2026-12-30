"""Zoom projection lens, 13 elements, 160.08 to 320.19 mm, f/4.4 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d23, d26
    1: (5.78, 66.38, 2.0, 14.097964),
    2: (16.29, 39.12, 18.75, 13.658413),
    3: (24.32, 7.4, 42.44, 13.818822),
}


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (89.248, 3.9, 1.69895),  # 1
        (48.948, 17.2, 1.62299),
        (-2309.665, 0.2, None),
        (135.823, 3.5, 1.51633),
        (172.599, d5, None),  # 5
        (-314.523, 2.6, 1.51742),
        (59.396, 9.2, None),
        (-123.252, 2.4, 1.70154),
        (44.224, 6.65, 1.84666),
        (87.87, 5.95, None),  # 10
        (132.016, 4.5, 1.84666),
        (910.264, d12, None),
        (INF, 1.0, None),
        (120.444, 9.85, 1.72),
        (-88.869, 0.3, None),  # 15
        (-83.335, 2.9, 1.62004),
        (-169.996, 13.75, None),
        (-100.065, 3.2, 1.6727),
        (122.33, 1.63, None),
        (219.947, 8.1, 1.60311),  # 20
        (-118.258, 0.2, None),
        (-597.368, 4.3, 1.6968),
        (-187.434, d23, None),
        (INF, 201.5, None),
        (140.077, 13.5, 1.51633),  # 25
        (96193.094, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600490A/example-3")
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
