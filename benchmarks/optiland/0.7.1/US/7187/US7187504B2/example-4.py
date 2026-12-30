"""Zoom lens, 13 elements, 1 to 19.75 mm, f/1.65 to 3.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d18, d21, d26
    1: (0.14, 7.43, 0.45, 1.9, 0.398908),
    2: (5.13, 0.23, 1.81, 2.74, 0.391839),
    3: (6.08, 0.19, 0.22, 3.43, 0.396507),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.00223929, -0.000676013, 0.000350842, 0.000115932, 0.00015321, 0.000156987),
    14: (2.72962, -0.0113848, -0.00100212, 0.000260387, 0.000157109, -9.63308e-05),
    24: (-2.19862, -0.0146808, 0.0584113, -0.0138768, -0.0747825, 0.048141),
}  # fmt: skip


def rows(d6, d12, d18, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (8.769, 0.29, 1.84666),  # 1
        (6.493, 0.12, None),
        (6.993, 1.02, 1.43387),
        (-32.095, 0.05, None),
        (5.526, 0.85, 1.496999),  # 5
        (18.437, d6, None),
        (10.618, 0.15, 1.772499),
        (1.998, 0.68, None),
        (-2.941, 0.15, 1.603112),
        (2.815, 0.21, None),  # 10
        (3.281, 0.44, 1.92286),
        (8.599, d12, None),
        (INF, 0.32, None),
        (4.865, 0.7, 1.696797),
        (-8.557, 0.05, None),  # 15
        (12.257, 0.17, 1.846659),
        (2.317, 1.07, 1.696797),
        (-3.875, d18, None),
        (-4.74, 0.15, 1.603112),
        (1.451, 0.49, 1.84666),  # 20
        (2.504, d21, None),
        (2.389, 0.15, 1.84666),
        (1.2, 1.16, 1.583126),
        (-2.468, 0.24, None),
        (INF, 0.9, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7187504B2/example-4")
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
