"""Zoom lens, 6 elements, 6.81 to 19.82 mm, f/2.85 to 5.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (10.21, 5.91, 1.41),
    2: (4.2, 5.95, 4.34),
    3: (0.66, 6.02, 9.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000221409, 1.77359e-06, -8.59542e-07, 2.17513e-08),
    6: (0.0, -0.000581631, 7.05939e-06, 7.1818e-07, 7.05689e-08),
    9: (0.0, 0.00151118, 0.000178503, -1.9685e-05, 2.82432e-06),
    10: (-309.655, -0.0111996, 0.00106613, -0.000164863, 1.16951e-05),
    11: (0.0, -0.00595012, 0.000246173, -1.14677e-05, 1.07814e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (14898.846, 1.0, 1.883),  # 1
        (6.423, 2.11, None),
        (10.315, 1.3, 1.92286),
        (20.902, d4, None),
        (INF, 0.0, None),  # 5
        (4.307, 3.06, 1.497),
        (-7.02, 0.5, 1.6727),
        (-100.0, 1.27, 1.58913),
        (-15.9, d9, None),
        (-20.236, 1.0, 1.6935),  # 10
        (20.0, d11, None),
        (INF, 0.91, 1.53996),
        (INF, 0.28, None),
        (INF, 0.53, 1.51633),
        (INF, 0.59, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471459B2/example-3")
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
