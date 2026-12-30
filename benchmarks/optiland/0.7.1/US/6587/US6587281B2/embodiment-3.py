"""Zoom lens, 12 elements, 6.055 to 61.215 mm, f/2.8 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d21, d23
    1: (0.62, 24.72, 3.44, 4.36, 5.57, 1.009213),
    2: (12.77, 12.1, 0.99, 4.55, 8.39, 1.004828),
    3: (23.21, 2.29, 0.94, 9.57, 2.77, 1.004122),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (1.372, -0.00021721, -2.25003e-06, 0.0),
    21: (-0.548, 0.000151758, 3.49481e-06, -1.91684e-07),
}  # fmt: skip


def rows(d5, d10, d11, d16, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (37.643, 1.2, 1.84666),  # 1
        (23.94, 6.0, 1.603),
        (119.124, 0.1, None),
        (28.996, 3.5, 1.72916),
        (79.387, d5, None),  # 5
        (35.735, 1.2, 1.83481),
        (7.639, 5.89, None),
        (-22.117, 0.9, 1.51633),
        (10.853, 3.0, 1.84666),
        (37.122, d10, None),  # 10
        (INF, d11, None),
        (12.107, 2.5, 1.56384),
        (-21.714, 0.1, None),
        (6.922, 2.09, 1.53996),
        (10.137, 0.8, 1.84666),  # 15
        (5.676, d16, None),
        (-12.534, 0.8, 1.84666),
        (35.083, 2.5, 1.62588),
        (-22.535, 0.1, None),
        (12.691, 2.5, 1.58913),  # 20
        (-21.557, d21, None),
        (INF, 3.5, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587281B2/embodiment-3")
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
