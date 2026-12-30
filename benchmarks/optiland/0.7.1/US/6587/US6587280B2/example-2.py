"""Zoom lens for a video camera, 11 elements, 1 to 9.66 mm, f/1.65 to 3.19. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d13, d15, d18, d22
    1: (0.12, 1.0, 0.73, 0.78, 0.34, 0.6835),
    2: (0.62, 0.73, 0.76, 0.7, 0.42, 0.6837),
    3: (2.74, 0.1, 0.15, 0.92, 0.2, 0.7017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-2.91648, 0.00910989, -0.0270626, 1.10055, -7.88245, 14.6459),
    14: (-0.526692, -0.0246206, 0.0215409, -0.00761379, 0.0, 0.0),
    15: (-2684.27, 0.00154406, 0.0339283, -0.0206359, 0.00309788, 0.0),
    18: (-32.2054, -0.0672196, 0.219698, -0.231523, 0.0958875, 0.0265508),
}  # fmt: skip


def rows(d5, d12, d13, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (11.036, 0.17, 1.84666),  # 1
        (3.331, 0.82, 1.772499),
        (-31.931, 0.04, None),
        (2.974, 0.44, 1.804),
        (6.271, d5, None),  # 5
        (2.306, 0.12, 1.882997),
        (0.738, 0.33, None),
        (-1.105, 0.12, 1.882997),
        (2.522, 0.02, None),
        (1.809, 0.35, 1.84666),  # 10
        (-1.625, 0.12, 1.834807),
        (-6.628, d12, None),
        (INF, d13, None),
        (1.54, 0.65, 1.58313),
        (-34.653, d15, None),  # 15
        (1.819, 0.12, 1.92286),
        (1.073, 0.77, 1.6779),
        (-2.945, d18, None),
        (-9.817, 0.12, 1.834807),
        (3.595, 0.18, None),  # 20
        (INF, 0.9, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587280B2/example-2")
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
