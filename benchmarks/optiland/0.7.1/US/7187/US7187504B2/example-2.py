"""Zoom lens, 13 elements, 1 to 19.74 mm, f/1.65 to 3.69. Optiland 0.7.1.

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
    1: (0.15, 7.15, 0.47, 1.91, 0.426338),
    2: (5.2, 0.24, 1.94, 2.3, 0.416945),
    3: (6.16, 0.19, 0.22, 3.11, 0.448549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (3.03353, -0.0117616, -0.000778876, 3.47377e-05, 0.000153028, -6.81582e-05),
    24: (-2.1389, -0.0259604, 0.0758571, -0.0245756, -0.09179, 0.0635268),
}  # fmt: skip


def rows(d6, d12, d18, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (8.823, 0.29, 1.84666),  # 1
        (6.52, 0.12, None),
        (7.08, 0.97, 1.43387),
        (-35.977, 0.05, None),
        (5.567, 0.85, 1.496999),  # 5
        (21.044, d6, None),
        (14.019, 0.15, 1.772499),
        (2.002, 0.71, None),
        (-3.012, 0.15, 1.603112),
        (2.809, 0.21, None),  # 10
        (3.268, 0.44, 1.92286),
        (8.555, d12, None),
        (INF, 0.32, None),
        (4.87, 0.69, 1.696797),
        (-8.875, 0.05, None),  # 15
        (11.966, 0.17, 1.846659),
        (2.325, 1.05, 1.696797),
        (-3.871, d18, None),
        (-4.687, 0.15, 1.603112),
        (1.478, 0.49, 1.84666),  # 20
        (2.649, d21, None),
        (2.381, 0.15, 1.84666),
        (1.148, 1.05, 1.583126),
        (-2.582, 0.24, None),
        (INF, 0.9, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7187504B2/example-2")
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
