"""Zoom lens, 9 elements, 5.2 to 14.99 mm, f/2.8 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d17, d19, d22
    1: (18.14, 0.6, 1.0, 5.322992),
    2: (7.76, 5.31, 1.11, 5.318807),
    3: (1.6, 13.63, 1.18, 5.320259),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (1.31712, 0.000161687, -5.24932e-06, 4.02803e-07, -9.24138e-09),
    8: (-0.73713, -6.46089e-06, -3.23545e-07, 4.89215e-08, 0.0),
}  # fmt: skip


def rows(d6, d17, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (16.161, 2.37, 1.6968),  # 1
        (6.633, 2.39, None),
        (-225.404, 0.8, 1.6968),
        (9.846, 1.88, None),
        (18.316, 1.2, 1.82027),  # 5
        (-851.455, d6, None),
        (INF, 0.5, None),
        (9.189, 1.45, 1.6935),
        (66.74, 0.1, None),
        (6.77, 1.34, 1.60311),  # 10
        (8.572, 1.2, None),
        (23.789, 1.63, 1.84666),
        (5.961, 1.24, None),
        (-68.28, 1.14, 1.48749),
        (-11.535, 0.1, None),  # 15
        (9.699, 1.37, 1.48749),
        (100.231, d17, None),
        (15.312, 1.16, 1.48749),
        (149.289, d19, None),
        (INF, 2.0, 1.5168),  # 20
        (INF, 1.1, 1.54072),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969878A/example-1")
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
