"""Zoom lens, 7 elements, 18.72 to 53.14 mm, f/3.47 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.94  # no value depends on it

POSITIONS = {  # d6, d15, d16
    1: (35.51, 0.0, 35.513206),
    2: (13.16, 5.35, 43.87498),
    3: (1.6, 13.2, 56.15333),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.30054e-05, -1.07741e-07, 1.85961e-10, -2.83514e-12),
}  # fmt: skip


def rows(d6, d15, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (33.339, 1.5, 1.622992),  # 1
        (16.771, 6.42, None),
        (114.339, 2.1, 1.62),
        (15.296, 5.49, None),
        (23.448, 3.2, 1.72825),  # 5
        (55.585, d6, None),
        (27.384, 2.3, 1.570989),
        (-550.424, 1.09, None),
        (INF, 2.5, None),
        (21.586, 3.6, 1.570989),  # 10
        (-48.319, 0.27, None),
        (-32.365, 8.46, 1.740769),
        (18.054, 0.74, None),
        (58.094, 2.7, 1.581439),
        (-23.519, d15, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7869135B2/example-1")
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
