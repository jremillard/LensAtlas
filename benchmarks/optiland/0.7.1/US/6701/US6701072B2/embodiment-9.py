"""Zoom lens, 7 elements, 28.97 to 96.6 mm, f/5.8 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (4.23, 10.09, 6.595599),
    2: (10.14, 4.56, 24.57435),
    3: (17.02, 1.13, 48.87975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00010208, 1.1125e-06, -4.9781e-08, 8.142e-10),
    12: (0.0, 6.8458e-05, -9.4152e-07, 1.4932e-08, -2.8325e-11),
    13: (0.0, -1.525e-05, -9.532e-07, 8.6745e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-34.4901, 1.6905, 1.84666),  # 1
        (-62.8039, 0.7166, None),
        (22.3757, 2.8629, 1.51633),
        (-129.3448, d4, None),
        (INF, 1.3, None),  # 5
        (-11.6081, 3.6275, 1.741),
        (-27.7487, 0.1, None),
        (36.7975, 2.9192, 1.51633),
        (-21.8415, 0.3602, None),
        (-55.1703, 1.9131, 1.58313),  # 10
        (-14.931, d11, None),
        (-25.8923, 2.6158, 1.5753),
        (-22.5722, 2.8194, None),
        (-11.8128, 1.4379, 1.79952),
        (-158.17, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6701072B2/embodiment-9")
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
