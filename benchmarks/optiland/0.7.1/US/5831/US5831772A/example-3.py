"""Zoom lens, 9 elements, 39.14 to 105.77 mm, f/4.2 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d17
    1: (1.8, 16.85, 4.642736),
    2: (8.14, 8.76, 21.87122),
    3: (15.24, 2.38, 45.40776),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.4, -1.75e-05, -5.74e-08, -2.55e-09, -6.06e-12),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (26.46, 1.2, 1.80518),  # 1
        (17.89, 0.5, None),
        (17.06, 4.0, 1.63854),
        (98.66, d4, None),
        (INF, 2.1, None),  # 5
        (-17.48, 1.5, 1.717),
        (8.8, 7.86, 1.64769),
        (-23.57, 0.2, None),
        (31.87, 1.2, 1.84666),
        (13.28, 5.4, 1.58313),  # 10
        (-22.13, d11, None),
        (-31.89, 2.8, 1.84666),
        (-21.36, 0.2, None),
        (-27.64, 1.5, 1.72),
        (2438.66, 5.12, None),  # 15
        (-20.66, 1.8, 1.58913),
        (-132.61, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831772A/example-3")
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
