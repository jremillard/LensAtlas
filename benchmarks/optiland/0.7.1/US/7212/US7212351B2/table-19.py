"""Zoom lens, 6 elements, 6.378 to 18.684 mm, f/3.03 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (9.87, 7.294, 0.463),
    2: (3.902, 6.919, 3.559),
    3: (0.725, 6.287, 9.344),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00064913, -1.9359e-05, 3.03e-07, -6.0365e-08),
    6: (0.0, -0.0018351, -4.6465e-05, -9.0296e-06, 0.0),
    9: (0.0, 0.00031401, 9.6298e-06, -6.4092e-06, 4.6545e-07),
    10: (-12.3438, -0.0095794, 0.0010572, -0.00010738, 3.8669e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (40.542, 1.0, 1.883),  # 1
        (4.735, 1.204, None),
        (9.223, 1.9, 1.79491),
        (68.819, d4, None),
        (INF, 0.0, None),  # 5
        (10.713, 2.3, 1.60738),
        (-18.391, 0.7, 1.80518),
        (28.012, 2.263, 1.497),
        (-4.673, d9, None),
        (-5.423, 1.0, 1.51633),  # 10
        (471.117, d11, None),
        (INF, 0.86, 1.53996),
        (INF, 0.27, None),
        (INF, 0.5, 1.51633),
        (INF, 0.68, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212351B2/table-19")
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
