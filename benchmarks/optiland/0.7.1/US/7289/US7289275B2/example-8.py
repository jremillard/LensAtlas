"""Zoom lens, 7 elements, 5.6 to 21.39 mm, f/2.8 to 6.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (18.08, 4.02, 0.5026),
    2: (3.56, 21.78, 0.477912),
    3: (2.49, 26.79, 0.458956),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.7266, 0.00106844, 4.12539e-06, -4.57521e-07, 1.16819e-08),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (56.335, 1.7, 1.6935),  # 1
        (4.974, 3.49, None),
        (9.269, 1.85, 1.84666),
        (13.65, d4, None),
        (INF, 0.7, None),  # 5
        (14.159, 2.15, 1.719995),
        (-39.252, 0.1, None),
        (6.742, 2.45, 1.603112),
        (-13.884, 1.9, 1.8061),
        (5.305, 1.6, None),  # 10
        (70.397, 1.6, 1.772499),
        (-21.912, d12, None),
        (21.213, 1.6, 1.48749),
        (-35.146, 5.0, None),
        (INF, 0.81, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289275B2/example-8")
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
