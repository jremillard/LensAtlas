"""Zoom lens, 12 elements, 7.22 to 40.66 mm, f/2.91 to 4.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d10, d17, d20, d25
    1: (0.6, 16.9, 6.48, 4.7, 0.803052),
    2: (8.19, 2.85, 7.42, 14.3, 0.7961897),
    3: (14.58, 1.33, 16.43, 11.34, 0.788538),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.024392e+22, 2.943412e-06, 3.453754e-08, -3.601493e-10, 1.430522e-12),
    10: (-1609220000000000.0, 0.000125915, -1.22993e-06, 1.90144e-07, -3.11426e-09),
    12: (-2.9616, 0.000556632, -1.10254e-05, 4.20652e-07, -1.10624e-08),
    14: (-0.541148, -0.000176849, 3.88219e-06, -7.81247e-07, 3.20961e-08),
    18: (-0.722712, 4.5289e-05, -4.39659e-06, 1.40067e-07, -1.29251e-09),
    19: (-23.8712, 0.000749915, -1.82994e-05, 3.91744e-07, -6.07532e-09),
}  # fmt: skip


def rows(d3, d10, d17, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (23.229, 3.33, 1.63733),  # 1
        (-115.75, 0.05, 1.57159),
        (-4474.963, d3, None),
        (18.941, 0.75, 1.885),
        (6.14, 3.55, None),  # 5
        (-11.777, 0.7, 1.7743),
        (61.767, 0.12, None),
        (13.648, 1.68, 1.85),
        (46.001, 0.05, 1.57159),
        (1925.768, d10, None),  # 10
        (INF, 0.24, None),
        (8.071, 1.89, 1.59758),
        (-28.398, 1.22, None),
        (9.347, 0.05, 1.57159),
        (9.107, 1.63, 1.78),  # 15
        (-26.41, 0.75, 1.85),
        (5.751, d17, None),
        (20.828, 0.05, 1.57159),
        (13.441, 1.85, 1.71986),
        (-157.047, d20, None),  # 20
        (INF, 1.2, 1.51633),
        (INF, 0.72, 1.55232),
        (INF, 0.8, None),
        (INF, 0.5, 1.50378),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136237B2/embodiment-4")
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
