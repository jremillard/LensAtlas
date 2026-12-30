"""Zoom lens, 11 elements, 4.8 to 84.06 mm, f/2.88 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d10, d17, d20
    1: (1.0, 25.31, 4.58, 7.65),
    2: (19.85, 6.63, 9.71, 15.04),
    3: (36.05, 1.02, 36.86, 6.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -0.000164641, -1.25273e-07, -1.52786e-07, 6.35841e-09, -1.1324e-10),
    18: (0.0, -0.000205221, -3.78968e-07, -6.13299e-08, -1.70589e-09, 0.0),
    20: (0.0, -0.000148476, 1.05013e-06, -3.01859e-07, 1.25913e-08, -2.82626e-10),
}  # fmt: skip


def rows(d5, d10, d17, d20):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (42.148, 2.0, 1.84666),  # 1
        (29.744, 4.82, 1.497),
        (114.476, 0.1, None),
        (47.643, 3.28, 1.747989),
        (237.152, d5, None),  # 5
        (36.81, 1.1, 1.883),
        (7.432, 4.82, None),
        (-26.569, 0.9, 1.8042),
        (8.523, 3.3, 1.84666),
        (397.026, d10, None),  # 10
        (INF, 2.47, None),
        (7.998, 2.52, 1.542054),
        (39.343, 1.43, None),
        (17.327, 0.84, 1.84666),
        (8.423, 1.38, None),  # 15
        (15.371, 2.46, 1.497),
        (-20.462, d17, None),
        (16.997, 1.93, 1.53048),
        (111.561, 1.2, 1.62017),
        (39.993, d20, None),  # 20
        (INF, 3.5, 1.51633),
        (INF, 1.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7339748B2/example-3")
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
