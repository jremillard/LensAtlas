"""Zoom lens, 6 elements, 7.512 to 21.635 mm, f/2.88 to 4.76. Optiland 0.7.1.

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
    1: (16.35, 4.2, 5.83),
    2: (5.11, 4.23, 10.66),
    3: (1.03, 4.65, 15.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.501, 0.0013959, -2.94154e-05, 6.7301e-07, -7.13429e-09),
    6: (-2.429, 0.00161259, -1.94631e-05, 2.01443e-06, -5.44542e-08),
    9: (-4.333, 0.0022779, 1.03782e-05, 2.09837e-05, -4.69417e-07),
    10: (0.0, -0.000147199, 5.67379e-06, 4.82046e-07, -1.84788e-08),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-200.434, 0.9, 1.8061),  # 1
        (6.474, 1.53, None),
        (9.933, 2.02, 2.00069),
        (21.902, d4, None),
        (INF, -0.63, None),  # 5
        (5.753, 2.06, 1.8061),
        (35.23, 1.27, 1.84666),
        (5.202, 2.06, 1.58313),
        (16.552, d9, None),
        (14.0, 1.24, 1.52542),  # 10
        (41.056, d11, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.43, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471459B2/example-10")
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
