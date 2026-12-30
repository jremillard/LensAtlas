"""Zoom lens, 6 elements, 8.16 to 23.517 mm, f/2.8 to 4.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (18.86, 9.32, 3.39),
    2: (9.05, 13.42, 4.08),
    3: (2.59, 25.08, 3.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.64, -1.93128e-05, 3.09412e-06, -1.14942e-07, 1.33472e-09),
    6: (0.0, -0.000303396, -8.09623e-06, -2.93773e-07, -5.59229e-09),
    7: (0.0, -2.34522e-05, -7.40484e-06, -3.02179e-07, -2.62318e-10),
    12: (0.0, 9.38135e-05, -2.59439e-06, 4.06888e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (486.879, 1.2, 1.76802),  # 1
        (6.645, 1.84, None),
        (11.096, 2.64, 1.90366),
        (29.983, d4, None),
        (INF, 0.2, None),  # 5
        (9.545, 2.4, 1.58313),
        (-27.157, 0.1, None),
        (11.231, 2.31, 1.7725),
        (-10.413, 0.7, 1.64769),
        (5.145, d10, None),  # 10
        (18.541, 1.74, 1.58313),
        (-48.356, d12, None),
        (INF, 0.86, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.43, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7277233B2/example-3")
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
