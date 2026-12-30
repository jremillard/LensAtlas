"""Zoom lens, 8 elements, 3.33 to 9.37 mm, f/2.8 to 4.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d10, d14, d20
    1: (6.09, 0.5, 1.46, 0.5154427),
    2: (3.13, 1.42, 3.5, 0.5224096),
    3: (0.69, 4.4, 2.97, 0.5339462),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0048626, -0.00025107, 9.2245e-06),
    4: (0.0, 0.00035638, -8.5272e-05, -1.1454e-06),
    6: (0.0, -0.00021138, -7.4751e-05, -6.3469e-06),
    10: (0.0, 0.0077897, 0.00076306, 0.00018375),
    14: (0.0, -0.0032368, -0.0009036, -3.8692e-05),
    16: (0.0, 0.0021287, -4.2152e-05, 8.9406e-07),
}  # fmt: skip


def rows(d4, d10, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-5.75, 0.5, 1.5891),  # 1
        (3.47, 0.59, None),
        (5.82, 0.94, 1.7552),
        (31.33, d4, None),
        (INF, 0.0, None),  # 5
        (3.95, 0.91, 1.6204),
        (-11.2, 0.23, None),
        (4.74, 0.93, 1.6204),
        (-6.12, 0.5, 1.7215),
        (4.17, d10, None),  # 10
        (-3.02, 0.5, 1.4875),
        (-3.58, 0.1, None),
        (5.39, 0.5, 1.4875),
        (2.61, d14, None),
        (6.96, 1.5, 1.5891),  # 15
        (-6.11, 0.1, None),
        (INF, 1.44, 1.5477),
        (INF, 0.8, None),
        (INF, 0.6, 1.5163),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042651B2/embodiment-9")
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
