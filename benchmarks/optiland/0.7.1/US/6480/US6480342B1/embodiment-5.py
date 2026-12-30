"""Zoom lens, 7 elements, 39.33 to 111.1 mm, f/4.86 to 11.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (14.51, 9.602802),
    2: (6.58, 37.54606),
    3: (2.84, 74.71841),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (22.142, 0.000115887, 3.41453e-07, 2.99342e-08, -7.24684e-10, 9.31084e-12),
    8: (5.751, 6.66471e-05, 1.67567e-07, 8.31432e-09, -1.42366e-10, 1.07706e-12),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 1.35, 1.8061),  # 1
        (50.0, 0.15, 1.5254),
        (75.448, 5.96, None),
        (77.034, 1.6, 1.6727),
        (25.481, 4.26, 1.56384),  # 5
        (-14.234, 1.0, None),
        (INF, d7, None),
        (-81.768, 2.1, 1.52542),
        (-219.349, 0.29, None),
        (-1886.759, 3.65, 1.58144),  # 10
        (-39.872, 3.82, None),
        (-10.918, 1.55, 1.72916),
        (-48.249, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480342B1/embodiment-5")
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
