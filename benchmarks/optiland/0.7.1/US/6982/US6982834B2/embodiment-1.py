"""Zoom lens, 6 elements, 4.5 to 14.8 mm, f/2.8 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (16.93, 5.18, 0.019223),
    2: (8.38, 9.5, 0.031171),
    3: (3.02, 18.4, 0.087808),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-2.5588, 0.00072761, 0.0011606, -0.00036642, -1.8795e-05, 2.6232e-05, -4.9511e-06, 3.9258e-07, -1.1526e-08),
    2: (-3.54, 0.00028736, 0.0051903, -0.00096874, -7.6141e-06, 2.2983e-05, 1.0817e-07, -6.4849e-07, 5.3594e-08),
    9: (-2.78, 0.0, 0.0037223, 0.0, -0.00011003, 0.0, 1.4793e-06, 0.0, -3.3948e-07),
    10: (-1.49331, 0.0, 0.0018897, 0.0, 6.1424e-05, 0.0, -1.1559e-07, 0.0, -2.4368e-07),
    11: (-0.30812, -0.00028747, 0.00044261, -5.8351e-05, 5.9957e-05, -4.7091e-07, -6.0427e-07, 4.9554e-09, 4.4525e-08),
    12: (-1.14868, 0.0012958, -0.00036363, 0.000299, 2.967e-06, -8.5937e-07, 2.0894e-06, 4.2969e-08, -4.8841e-09),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (196.8152, 1.22, 1.80348),  # 1
        (4.9692, 2.59, None),
        (9.277, 2.33, 1.92286),
        (17.4383, d4, None),
        (INF, 0.4, None),  # 5
        (5.4254, 3.76, 1.713),
        (-51.9426, 0.7, 1.84666),
        (4.4522, 0.11, None),
        (4.2683, 2.06, 1.68893),
        (20.9393, d10, None),  # 10
        (12.7985, 1.66, 1.56865),
        (-189.6443, 3.12, None),
        (INF, 1.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6982834B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
