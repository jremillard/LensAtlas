"""Zoom lens, 5 elements, 5.94 to 11.32 mm, f/2.88 to 3.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (10.0, 1.88, 6.5, 1.645162),
    2: (4.95, 2.36, 8.41, 1.648669),
    3: (1.83, 2.44, 10.71, 1.649249),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.4512, 0.00286883, -7.56312e-05, 2.21524e-06, -2.94019e-08),
    6: (0.105429, -0.000583774, -1.82882e-06, -7.07247e-06, 2.1946e-07),
    9: (0.0, 0.00236157, 0.000305508, -3.90876e-05, 4.81403e-06),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (92.887, 1.2, 1.85),  # 1
        (4.252, 1.4, None),
        (7.594, 1.5, 1.84666),
        (28.518, d4, None),
        (INF, 0.7, None),  # 5
        (4.46, 1.9, 1.7725),
        (-34.134, 0.2, None),
        (62.804, 0.9, 1.8331),
        (4.552, d9, None),
        (50.067, 1.3, 1.48749),  # 10
        (-7.978, d11, None),
        (INF, 1.0, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061685B2/embodiment-2")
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
