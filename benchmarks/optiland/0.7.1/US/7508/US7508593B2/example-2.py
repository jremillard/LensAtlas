"""Zoom lens, 9 elements, 6.42 to 44.85 mm, f/3.5 to 4.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d10, d13, d18, d20
    1: (0.7, 11.15, 17.82, 3.99, 7.59),
    2: (7.51, 4.33, 8.47, 13.46, 7.45),
    3: (11.35, 0.5, 0.5, 25.94, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.34741e-05, 1.1764e-08, -3.40284e-09, 4.01722e-11),
    8: (0.0, -0.00059354, -1.73598e-06, -1.41556e-08, -7.24531e-09),
    14: (0.0, -0.00020371, -1.29966e-06, 1.80688e-08, -1.05297e-09),
    15: (0.0, 0.000212348, -1.24892e-06, 5.4075e-08, -1.11623e-09),
    20: (0.0, 5.40754e-05, 1.86019e-06, -1.47162e-07, 2.77271e-09),
}  # fmt: skip


def rows(d6, d10, d13, d18, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (252.674, 1.2, 1.92286),  # 1
        (25.849, 1.55, None),
        (INF, 13.8, 1.801),
        (INF, 0.2, None),
        (18.961, 2.85, 1.77377),  # 5
        (-36.901, d6, None),
        (-24.023, 1.0, 1.8061),
        (6.787, 1.9, None),
        (17.424, 1.45, 1.92286),
        (48.482, d10, None),  # 10
        (21.867, 1.43, 1.92286),
        (44.453, 0.62, None),
        (INF, d13, None),
        (8.026, 4.33, 1.497),
        (-17.674, 0.2, None),  # 15
        (32.791, 3.06, 1.618),
        (-10.025, 0.7, 1.64769),
        (6.7, d18, None),
        (19.385, 2.24, 1.497),
        (-28.616, d20, None),  # 20
        (INF, 0.75, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7508593B2/example-2")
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
