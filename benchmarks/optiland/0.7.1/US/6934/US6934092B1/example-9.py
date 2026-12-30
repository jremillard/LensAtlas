"""Zoom lens, 5 elements, 1 to 1.93 mm, f/3.5 to 4.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d9, d11, d13
    1: (3.32, 0.47, 0.42, 0.662536),
    2: (1.46, 0.17, 0.61, 0.670771),
    3: (0.43, 0.07, 0.81, 0.670603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.31928, 0.00951923, -0.0243528, 0.0743365, -1.37594),
    11: (17.7845, 0.424155, 0.0271348, -0.000458833, -2.37309),
}  # fmt: skip


def rows(d8, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (26.066, 0.31, 1.834),  # 1
        (-13.666, 0.06, None),
        (5.337, 0.21, 1.84668),
        (2.606, 0.24, None),
        (2.465, 0.17, 1.719995),  # 5
        (1.075, 0.66, None),
        (1.265, 0.31, 1.834),
        (1.505, d8, None),
        (INF, d9, None),
        (0.874, 1.04, 1.455999),  # 10
        (-4.633, d11, None),
        (INF, 0.64, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6934092B1/example-9")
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
