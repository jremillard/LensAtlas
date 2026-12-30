"""Zoom projection lens, 12 elements, 16.7 to 24.72 mm, f/1.95 to 2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.83  # no value depends on it

POSITIONS = {  # d6, d8, d10, d13, d21, d26
    1: (2.5, 17.06, 42.74, 2.74, 0.6, 10.13097),
    2: (3.25, 0.7, 27.32, 12.28, 22.08, 10.12619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 2.493e-05, -1.058e-07, 5.033e-10, -1.175e-12, 1.325e-15),
    4: (-4.329, 3.906e-05, -2.308e-07, 8.147e-10, -2.078e-12, 1.095e-15),
}  # fmt: skip


def rows(d6, d8, d10, d13, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (36.67, 1.9, 1.7495),  # 1
        (18.15, 6.53, None),
        (60.0, 2.8, 1.52996),
        (25.02, 9.64, None),
        (-23.05, 1.5, 1.60311),  # 5
        (61.26, d6, None),
        (113.97, 6.79, 1.60342),
        (-30.87, d8, None),
        (105.54, 3.13, 1.7725),
        (-185.06, d10, None),  # 10
        (39.55, 3.47, 1.5168),
        (458.65, 17.82, None),
        (INF, d13, None),
        (116.12, 1.0, 1.834),
        (22.36, 5.34, 1.48749),  # 15
        (-35.57, 2.47, None),
        (-22.27, 1.1, 1.834),
        (37.93, 5.03, 1.48749),
        (-44.66, 0.2, None),
        (78.17, 7.68, 1.48749),  # 20
        (-25.67, d21, None),
        (84.14, 2.96, 1.80518),
        (-255.33, 1.0, None),
        (INF, 28.0, 1.51633),
        (INF, 18.0, 1.80518),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7545578B2/example-3")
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
print(json.dumps(out))
