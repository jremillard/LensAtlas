"""Zoom lens, 13 elements, 29.11 to 101.99 mm, f/4.3 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d15, d17, d23
    1: (9.33, 0.8, 2.47, 7.08, 6.191984),
    2: (5.66, 5.05, 1.7, 2.85, 22.52117),
    3: (0.9, 8.28, 1.0, 0.75, 49.35131),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (4.6, -0.000107, -8.17e-07, -1.35e-08),
    11: (4.71, -8.41e-05, -1.4e-07, -8.96e-09),
    14: (1.27, 1.56e-05, 1.44e-07, 1.18e-09),
    15: (-2.63, -0.000115, 2.26e-07, -1.31e-09),
}  # fmt: skip


def rows(d5, d9, d15, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (95.83, 3.2, 1.51633),  # 1
        (-53.56, 0.61, None),
        (-35.06, 1.2, 1.804),
        (17.05, 3.28, 1.84665),
        (74.99, d5, None),  # 5
        (15.96, 1.0, 1.84665),
        (11.49, 4.3, 1.48749),
        (-19.95, 1.0, 1.84665),
        (-27.33, d9, None),
        (INF, 3.5, None),  # 10
        (-24.67, 2.3, 1.80518),
        (-46.17, 0.19, None),
        (-34.22, 1.2, 1.65159),
        (356.16, 5.5, 1.74319),
        (-13.76, d15, None),  # 15
        (-19.38, 2.5, 1.51633),
        (-15.27, d17, None),
        (-31.26, 2.3, 1.84665),
        (-20.72, 0.71, None),
        (-24.0, 1.3, 1.69679),  # 20
        (837.91, 3.73, None),
        (-21.23, 1.5, 1.77249),
        (171.78, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-24")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
