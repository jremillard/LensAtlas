"""Zoom lens, 12 elements, 217.12 to 310.56 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d26
    1: (5.07, 53.55, 338.64948),
    2: (16.15, 34.08, 346.903757),
    3: (24.17, 11.92, 361.185826),
}


def rows(d5, d13, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (137.39, 6.65, 1.80518),  # 1
        (93.62, 17.4, 1.51633),
        (1018.72, 0.2, None),
        (170.6, 9.55, 1.51633),
        (INF, d5, None),  # 5
        (-1182.18, 3.6, 1.60311),
        (55.99, 12.06, None),
        (-193.57, 3.1, 1.6968),
        (159.9, 2.01, None),
        (96.01, 8.9, 1.74077),  # 10
        (88499.31, 17.02, None),
        (-81.48, 13.8, 1.51633),
        (-96.42, d13, None),
        (INF, 2.0, None),
        (190.63, 10.3, 1.60311),  # 15
        (-217.99, 9.87, None),
        (-120.4, 4.0, 1.66998),
        (-370.9, 46.64, None),
        (-326.66, 4.2, 1.834),
        (326.66, 2.54, None),  # 20
        (5050.18, 9.85, 1.497),
        (-123.29, 0.2, None),
        (270.76, 13.05, 1.48749),
        (-172.04, 5.0, None),
        (INF, 15.0, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257134A/example-1")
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
