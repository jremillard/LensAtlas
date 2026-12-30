"""Zoom lens, 11 elements, 106.77 to 202.86 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d22
    1: (1.63, 38.23, 197.160283),
    2: (13.45, 23.66, 199.91236),
    3: (19.75, 5.98, 211.289193),
}


def rows(d5, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (131.62, 3.0, 1.80518),  # 1
        (69.38, 7.33, 1.51633),
        (-273.25, 0.2, None),
        (65.2, 5.45, 1.51633),
        (743.16, d5, None),  # 5
        (575.41, 1.8, 1.6968),
        (32.91, 7.4, None),
        (-47.06, 1.6, 1.71299),
        (106.61, 1.36, None),
        (80.75, 5.0, 1.80518),  # 10
        (-147.08, d11, None),
        (INF, 1.0, None),
        (192.49, 5.37, 1.51633),
        (-81.0, 2.8, None),
        (-39.83, 4.51, 1.7859),  # 15
        (-49.69, 33.49, None),
        (-258.28, 2.7, 1.84666),
        (245.63, 1.15, None),
        (569.29, 9.5, 1.51633),
        (-62.54, 0.2, None),  # 20
        (969.95, 5.3, 1.51633),
        (-153.12, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257134A/example-5")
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
