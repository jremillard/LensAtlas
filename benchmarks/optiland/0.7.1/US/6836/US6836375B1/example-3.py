"""Zoom lens, 6 elements, 4.41 to 8.42 mm, f/2.88 to 3.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (9.28, 1.85, 3.6, 0.9900821),
    2: (4.94, 2.97, 4.78, 0.99155),
    3: (1.84, 3.44, 6.62, 0.9822886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.96126, 0.00335138, -7.71219e-05, 9.68668e-07, 1.6684e-08),
    6: (-0.0107763, -0.000666938, -9.9411e-05, -7.73302e-06, 7.39438e-08),
    9: (0.0, 0.00549272, 0.0003911, -6.17978e-05, 2.81159e-05),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (150.907, 1.2, 1.80238),  # 1
        (3.48, 1.5, None),
        (7.119, 1.6, 1.84666),
        (28.495, d4, None),
        (INF, 0.7, None),  # 5
        (3.706, 2.0, 1.7433),
        (-14.268, 0.2, None),
        (-99.475, 0.7, 1.83243),
        (3.907, d9, None),
        (24.465, 1.4, 1.48749),  # 10
        (-7.584, d11, None),
        (INF, 2.5, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6836375B1/example-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
