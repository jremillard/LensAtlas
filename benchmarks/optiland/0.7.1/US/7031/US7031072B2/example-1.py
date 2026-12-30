"""Zoom lens, 11 elements, 4.61 to 44.51 mm, f/1.85 to 2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21
    1: (0.56, 14.61, 4.41, 7.17096),
    2: (11.07, 4.11, 1.86, 9.723491),
    3: (14.57, 0.61, 5.94, 5.637008),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.99537, -1.7401e-05, -2.2296e-06, 1.6753e-07, -3.7334e-09),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (38.786, 1.2, 1.84666),  # 1
        (19.031, 4.6, 1.6968),
        (1433.938, 0.17, None),
        (17.19, 2.86, 1.6968),
        (46.412, d5, None),  # 5
        (37.651, 0.7, 1.83481),
        (5.925, 1.81, None),
        (-16.833, 0.7, 1.7725),
        (9.13, 1.59, None),
        (12.637, 1.2, 1.92286),  # 10
        (53.33, d11, None),
        (8.204, 2.42, 1.58313),
        (-67.411, 1.04, None),
        (INF, 1.71, None),
        (16.48, 0.7, 1.84666),  # 15
        (7.376, 0.47, None),
        (16.155, 1.3, 1.60311),
        (-56.332, d18, None),
        (11.744, 2.5, 1.6968),
        (-9.481, 0.7, 1.80518),  # 20
        (-39.336, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7031072B2/example-1")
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
