"""Zoom lens, 6 elements, 7.511 to 21.633 mm, f/2.88 to 4.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.38  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (15.42, 4.1, 6.28),
    2: (4.74, 4.19, 11.59),
    3: (1.07, 4.41, 16.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.702, 0.0012921, -2.94031e-05, 6.63852e-07, -7.48401e-09),
    6: (-2.011, 0.0012927, -8.81428e-06, 1.57107e-06, -3.88466e-08),
    9: (0.0, 0.00194125, 3.03189e-05, 1.16357e-05, 1.55401e-07),
    10: (0.0, -0.000101517, 5.70765e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-55.947, 0.9, 1.8061),  # 1
        (6.646, 1.62, None),
        (11.161, 1.82, 2.00069),
        (30.512, d4, None),
        (INF, -0.67, None),  # 5
        (5.808, 3.51, 1.7432),
        (16.319, 0.6, 1.84666),
        (5.2, 1.36, 1.58313),
        (26.43, d9, None),
        (24.745, 1.24, 1.52542),  # 10
        (7929.558, d11, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.46, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471459B2/example-9")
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
