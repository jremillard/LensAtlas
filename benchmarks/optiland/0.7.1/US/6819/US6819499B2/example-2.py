"""Zoom lens, 9 elements, 4.375 to 12.649 mm, f/2.83 to 4.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d8, d16
    1: (16.57, 0.5),
    2: (6.83, 5.03),
    3: (1.0, 12.82),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.000368865, -1.90729e-06, -9.53501e-08, 8.24639e-12),
    10: (0.0, -0.000277414, 2.77354e-06, -4.45517e-07, 1.14044e-08),
    17: (0.0, -0.000292081, 1.48703e-05, -6.56437e-07, 1.022e-08),
}  # fmt: skip


def rows(d8, d16):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (15.773, 1.1, 1.6968),  # 1
        (9.476, 1.53, None),
        (14.021, 1.0, 1.6968),
        (8.058, 2.59, None),
        (40.949, 0.8, 1.883),  # 5
        (7.484, 2.33, None),
        (14.074, 2.21, 1.80518),
        (315.362, d8, None),
        (INF, 0.87, None),
        (8.943, 2.8, 1.60311),  # 10
        (-19.486, 1.74, None),
        (11.249, 3.34, 1.61272),
        (-8.479, 0.5, 1.74077),
        (5.482, 3.17, None),
        (15.126, 2.29, 1.60342),  # 15
        (-48.736, d16, None),
        (12.445, 1.39, 1.56384),
        (-250.472, 4.21, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6819499B2/example-2")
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
