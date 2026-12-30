"""Zoom lens, 13 elements, 16.4 to 27.3 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.82  # no value depends on it

POSITIONS = {  # d6, d11, d15, d24
    1: (18.553, 6.281, 7.721, 39.789),
    2: (4.145, 11.087, 2.916, 47.797),
    3: (0.916, 13.115, 0.888, 51.178),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.178e-06, 3.656e-10, -9.816e-13, 2.197e-15),
}  # fmt: skip


def rows(d6, d11, d15, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (56.83, 2.5, 1.79668),  # 1
        (22.588, 13.0, None),
        (203.139, 2.0, 1.84042),
        (29.159, 14.2, None),
        (29.712, 3.5, 1.80458),  # 5
        (37.859, d6, None),
        (35.294, 1.3, 1.80384),
        (16.316, 4.0, 1.48749),
        (160.741, 0.2, None),
        (35.749, 3.0, 1.60342),  # 10
        (-53.604, d11, None),
        (INF, 2.0, None),
        (-30.014, 2.5, 1.69911),
        (-12.979, 1.5, 1.64),
        (141.312, d15, None),  # 15
        (29.674, 3.5, 1.51823),
        (-229.981, 0.1, None),
        (92.266, 2.0, 1.79504),
        (28.825, 2.5, None),
        (-150.071, 3.0, 1.603),  # 20
        (-34.756, 0.1, None),
        (205.091, 8.0, 1.67025),
        (-15.837, 1.8, 1.86074),
        (-34.904, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5517361A/table-8")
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
