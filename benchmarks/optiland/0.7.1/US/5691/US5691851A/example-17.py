"""Zoom lens, 11 elements, 28.86 to 101.51 mm, f/3.57 to 9. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d9, d15, d21
    1: (1.1, 9.38, 1.94, 11.23, 6.992253),
    2: (1.47, 5.75, 5.81, 4.69, 26.700988),
    3: (3.38, 0.8, 8.87, 0.79, 57.205699),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (5.04, -4.96e-05, -1.08e-07, -1.67e-09),
    15: (-2.77, -0.00011, 1.43e-07, 1.38e-10),
}  # fmt: skip


def rows(d2, d6, d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (157.01, 3.0, 1.51633),  # 1
        (-53.1, d2, None),
        (-36.16, 1.3, 1.804),
        (22.09, 1.47, None),
        (23.23, 2.5, 1.84665),  # 5
        (111.27, d6, None),
        (14.89, 0.9, 1.84665),
        (10.8, 4.1, 1.49699),
        (-48.02, d9, None),
        (INF, 1.3, None),  # 10
        (-23.66, 3.42, 1.80518),
        (-49.46, 0.91, None),
        (-39.81, 1.0, 1.65159),
        (120.33, 3.7, 1.77249),
        (-14.4, d15, None),  # 15
        (-25.86, 2.3, 1.84665),
        (-19.73, 0.3, None),
        (-26.17, 1.3, 1.69679),
        (-71.0, 3.04, None),
        (-18.67, 1.5, 1.77249),  # 20
        (-1220.31, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-17")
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
