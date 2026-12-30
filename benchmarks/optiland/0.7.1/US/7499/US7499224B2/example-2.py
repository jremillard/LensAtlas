"""Zoom lens, 9 elements, 6.45 to 31.04 mm, f/3.33 to 4.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d10, d15, d20, d22
    1: (0.7, 13.23, 12.75, 3.92, 9.51),
    2: (7.92, 6.01, 5.38, 11.12, 9.64),
    3: (13.43, 0.5, 0.5, 20.46, 5.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.97943e-05, 8.78312e-09, -1.52761e-09, 1.68295e-11),
    8: (0.0, -0.000595118, -1.34035e-06, 8.79934e-08, -6.98166e-09),
    16: (0.0, -8.93128e-05, -1.02e-06, 1.30104e-08, -1.31039e-09),
    17: (0.0, 7.57998e-05, 3.06543e-07, -6.69238e-08, 4.94863e-12),
    22: (0.0, 8.1879e-05, -2.10127e-06, 5.26978e-08, 1.12678e-10),
}  # fmt: skip


def rows(d6, d10, d15, d20, d22):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (210.412, 1.04, 1.84666),  # 1
        (13.741, 2.15, None),
        (INF, 11.0, 1.801),
        (INF, 0.2, None),
        (18.216, 2.73, 1.7433),  # 5
        (-24.364, d6, None),
        (-20.008, 1.0, 1.8061),
        (7.299, 1.37, None),
        (21.981, 1.78, 1.92286),
        (-108.452, d10, None),  # 10
        (INF, 0.5, None),
        (INF, 9.5, 1.834),
        (INF, 0.17, None),
        (24.558, 1.4, 1.80518),
        (52.623, d15, None),  # 15
        (10.137, 4.19, 1.497),
        (-27.484, 1.79, None),
        (13.991, 2.32, 1.48749),
        (-91.86, 0.66, 1.80518),
        (7.838, d20, None),  # 20
        (27.168, 2.51, 1.52542),
        (-21.646, d22, None),
        (INF, 0.75, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 25
        (INF, 0.7, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7499224B2/example-2")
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
