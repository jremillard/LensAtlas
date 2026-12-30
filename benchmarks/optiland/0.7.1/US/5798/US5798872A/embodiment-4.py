"""Zoom lens, 8 elements, 4.8 to 14.4 mm, f/2.8 to 4.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d10, d16
    1: (1.66003, 12.91317, 7.79779, 1.01693),
    2: (9.1296, 5.44359, 5.56715, 3.24758),
    3: (12.57108, 2.00212, 1.5, 7.31473),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.00017097, -2.4272e-06, -4.2782e-08),
    11: (0.0, -0.00033609, -9.5814e-07, -7.9857e-08),
}  # fmt: skip


def rows(d2, d7, d10, d16):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (32.2822, 3.0, 1.51633),  # 1
        (1315.9478, d2, None),
        (31.8864, 1.0, 1.7725),
        (5.643, 3.7918, None),
        (-28.1638, 1.0, 1.48749),  # 5
        (21.7561, 2.4, 1.80518),
        (-200.0, d7, None),
        (INF, 1.0, None),
        (17.1706, 1.3, 1.51633),
        (17.847, d10, None),  # 10
        (7.2818, 3.7104, 1.6779),
        (-56.4418, 0.1319, None),
        (23.3804, 1.0, 1.84666),
        (6.5725, 0.8668, None),
        (21.4669, 2.2, 1.7725),  # 15
        (-20.1029, d16, None),
        (INF, 4.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.1, 1.51633),
        (INF, 4.22, 1.617),  # 20
        (INF, 1.0, None),
        (INF, 0.8, 1.51633),
        (INF, 1.1993, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798872A/embodiment-4")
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
