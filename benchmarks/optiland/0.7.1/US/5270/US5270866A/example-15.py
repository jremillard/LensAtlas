"""Zoom lens, 8 elements, 36 to 68 mm, f/3.6 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (5.89, 8.88, 12.29822),
    2: (0.99, 2.17, 39.78678),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    2: (0.0, 0.0, 2.08e-05, 9.55e-06, -1.03e-08, 1.66e-07, 9.24e-11, -1.38e-09, 7.38e-12, 9.5e-12),
    16: (0.0, -0.058, 7.37e-05, -0.000157, 1.11e-06, -2.94e-07, -1.1e-09, -7.33e-09, 3.74e-11, 2.68e-12),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-142.73, 1.19, 1.7725),  # 1
        (18.08, 0.39, None),
        (15.84, 3.5, 1.64769),
        (43.89, d4, None),
        (24.09, 2.83, 1.57135),  # 5
        (-60.56, 0.09, None),
        (11.08, 2.85, 1.57135),
        (45.12, 1.24, None),
        (-48.6, 2.01, 1.84666),
        (12.04, 1.16, None),  # 10
        (24.03, 2.14, 1.64769),
        (-19.08, 1.0, None),
        (INF, d13, None),
        (-24.01, 2.85, 1.72825),
        (-11.61, 1.93, None),  # 15
        (INF, 1.27, 1.72),
        (-51.8, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270866A/example-15")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
