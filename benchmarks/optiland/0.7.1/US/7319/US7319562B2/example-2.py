"""Zoom lens, 8 elements, 6.15 to 29.41 mm, f/3.6 to 6.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d7, d12, d14, d16
    1: (0.6, 14.0, 4.82, 1.44, 1.265484),
    2: (9.31, 3.77, 8.56, 2.48, 1.262453),
    3: (12.88, 0.4, 14.1, 1.73, 1.261663),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.959561, 0.000502248, 9.61875e-06, -4.59901e-08, 2.29715e-09),
    10: (0.0, -0.00071975, -3.33257e-05, -5.06616e-06, 0.0),
    13: (0.0, -2.1052e-05, 3.10586e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (26.243, 0.8, 1.84666),  # 1
        (16.487, 3.2, 1.772499),
        (319.961, d3, None),
        (223.029, 1.2, 1.86153),
        (5.25, 1.88, None),  # 5
        (7.696, 1.9, 1.92286),
        (12.255, d7, None),
        (7.056, 2.3, 1.603112),
        (-27.965, 0.1, None),
        (4.629, 1.4, 1.51633),  # 10
        (7.023, 1.0, 1.92286),
        (3.59, d12, None),
        (10.54, 2.2, 1.7433),
        (143.641, d14, None),
        (INF, 1.3, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7319562B2/example-2")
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
