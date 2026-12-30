"""Zoom lens, 7 elements, 8.068 to 23.275 mm, f/2.86 to 5.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (18.61, 4.6, 3.38),
    2: (9.15, 11.63, 2.0),
    3: (1.24, 20.83, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.74375e-05, -8.37511e-06, 4.11074e-07, -5.2866e-09),
    4: (0.0, -6.94729e-05, -7.63117e-06, 3.77509e-07, -5.46523e-09),
    6: (6.643, -0.00060202, -5.51363e-06, -7.20229e-07, 8.33261e-09),
    7: (-0.55, -0.000231108, 1.70053e-06, -6.41632e-07, 1.97033e-08),
    12: (0.0, 0.000151066, -5.40629e-06, 4.30502e-07, -1.1532e-07),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 1.5, 1.8061),  # 1
        (8.753, 2.71, None),
        (29.169, 2.35, 1.84666),
        (-102.659, d4, None),
        (INF, 0.8, None),  # 5
        (14.14, 2.1, 1.58313),
        (-24.946, 0.1, None),
        (5.904, 2.08, 1.691),
        (13.607, 1.37, 1.80518),
        (4.124, 1.46, None),  # 10
        (-131.935, 1.47, 1.51633),
        (-75.52, d12, None),
        (23.098, 2.22, 1.60311),
        (-22.809, d14, None),
        (INF, 0.95, 1.54771),  # 15
        (INF, 0.55, None),
        (INF, 0.5, 1.51633),
        (INF, 0.9, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7092170B2/embodiment-3")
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
