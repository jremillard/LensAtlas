"""Zoom lens, 9 elements, 28.50 to 138.00 mm, f/4.8 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16
    1: (1.8, 3.1, 11.63, 8.00428),
    2: (9.02, 2.8, 3.57, 38.921641),
    3: (14.7, 0.3, 3.48, 64.943667),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 3.322e-05, 3.9879e-07, -3.5918e-09),
    10: (0.0, 0.00016388, 1.0725e-06, -1.0973e-08),
    13: (0.0, 5.742e-05, 6.1735e-07, 1.0702e-08),
    14: (0.0, -4.6592e-05, 1.0334e-06, 6.0275e-09),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-28.382, 1.0, 1.84666),  # 1
        (-51.19, 0.1, None),
        (34.0, 3.0, 1.60311),
        (-50.661, d4, None),
        (-16.815, 1.0, 1.7725),  # 5
        (10.426, 2.86, 1.80518),
        (28.589, d7, None),
        (10.888, 1.0, 1.80518),
        (7.502, 3.7, 1.58913),
        (-108.815, 0.2, None),  # 10
        (43.46, 2.4, 1.51633),
        (-21.272, d12, None),
        (-113.135, 2.8, 1.58547),
        (-23.031, 3.16, None),
        (-9.678, 1.3, 1.72916),  # 15
        (768.406, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7164540B2/table-4")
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
