"""Zoom lens, 8 elements, 4.31 to 11.07 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.22  # no value depends on it

POSITIONS = {  # d2, d6, d11, d13, d17, d19
    1: (1.73, 8.97, 0.7, 2.2, 0.8, 2.105582),
    2: (4.77, 2.71, 1.74, 1.16, 4.02, 1.983993),
    3: (3.93, 0.8, 2.7, 0.2, 6.77, 1.928978),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000467167, 4.28221e-05, -2.21266e-06, 1.51236e-07),
    15: (0.0, 0.00145364, -1.39989e-05, 4.64898e-06, -4.92888e-07),
}  # fmt: skip


def rows(d2, d6, d11, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (15.162, 1.0, 1.525479),  # 1
        (6.88, d2, None),
        (18.453, 1.0, 1.697),
        (4.373, 1.24, None),
        (8.151, 1.45, 1.847),  # 5
        (9.729, d6, None),
        (15.609, 1.47, 1.49367),
        (-9.984, 0.2, None),
        (4.988, 1.46, 1.500343),
        (30.44, 0.7, None),  # 10
        (INF, d11, None),
        (-16.597, 1.0, 1.830259),
        (14.364, d13, None),
        (8.591, 1.49, 1.583126),
        (-9.222, 0.84, None),  # 15
        (-4.325, 1.18, 1.847),
        (-5.692, d17, None),
        (INF, 3.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6191896B1/example-7")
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
