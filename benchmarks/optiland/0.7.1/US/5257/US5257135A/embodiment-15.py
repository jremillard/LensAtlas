"""Zoom lens, 6 elements, 28.8 to 82.5 mm, f/4.6 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (1.0, 25.753, 37.884216),
    2: (7.656, 11.149, 49.484689),
    3: (23.356, 1.5, 61.128592),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.4308e-08, -7.844e-09, -2.0536e-12, 0.0),
    3: (0.0, -1.664e-06, -8.8888e-09, 3.0593e-11, 0.0),
    4: (0.0, 9.0826e-07, 1.1064e-08, 1.7615e-11, 0.0),
    5: (0.0, 1.5776e-05, -1.2957e-07, 2.4863e-10, 0.0),
    7: (0.0, -4.3133e-05, 1.3659e-07, 1.0589e-09, -7.7077e-12),
    8: (0.0, -6.0242e-05, 1.0352e-07, -1.1022e-09, -2.6664e-12),
    10: (0.0, -1.1383e-05, 5.8691e-08, -2.9413e-09, 2.5035e-11),
    12: (0.0, 3.8401e-05, -5.6513e-08, -1.5405e-09, 0.0),
    13: (0.0, 0.00010034, 2.5007e-07, 2.614e-09, 0.0),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (405.408, 2.0, 1.77551),  # 1
        (50.266, 1.2, None),
        (30.026, 8.0, 1.6425),
        (-715.584, d4, None),
        (141.354, 1.7, 1.7725),  # 5
        (12.667, 5.3, None),
        (28.492, 2.9, 1.70055),
        (74.913, d8, None),
        (INF, 1.0, None),
        (15.511, 4.8, 1.618),  # 10
        (-97.241, 5.3, None),
        (-50.963, 5.6, 1.84666),
        (448.797, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257135A/embodiment-15")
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
