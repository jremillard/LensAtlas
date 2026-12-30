"""Zoom lens, 9 elements, 5.07 to 17.37 mm, f/3.3 to 5.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.25  # no value depends on it

POSITIONS = {  # d7, d15, d17
    1: (16.58, 3.27, 3.9),
    2: (8.94, 2.93, 11.88),
    3: (1.98, 16.25, 5.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.000168882, -4.89187e-06, -4.47919e-08, 2.02995e-09, -1.74477e-10),
    9: (0.0, -0.000299481, -1.32415e-05, 6.1001e-07, -3.03819e-08, 0.0),
    10: (0.0, 1.74109e-05, -6.7133e-06, 1.81593e-07, -1.56812e-08, 0.0),
    18: (0.0, -0.000925614, 7.45283e-05, -3.13454e-06, 2.8974e-08, 0.0),
    19: (0.0, -0.00205197, 0.00029236, -1.69661e-05, 4.22694e-07, -4.07295e-09),
}  # fmt: skip


def rows(d7, d15, d17):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (37.208, 1.0, 1.85135),  # 1
        (6.337, 3.1, None),
        (INF, 7.8, 1.83481),
        (INF, 0.2, None),
        (-1172.817, 0.66, 1.497),  # 5
        (10.191, 1.69, 1.90366),
        (29.145, d7, None),
        (INF, 0.75, None),
        (11.445, 3.16, 1.59201),
        (-14.097, 0.1, None),  # 10
        (7.662, 2.0, 1.72916),
        (-47.575, 0.1, None),
        (-291.192, 1.51, 1.883),
        (-10.276, 0.66, 1.90366),
        (4.48, d15, None),  # 15
        (36.574, 0.7, 1.804),
        (14.427, d17, None),
        (10.155, 3.55, 1.58913),
        (-14.054, 0.5, None),
        (INF, 0.5, 1.54771),  # 20
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7791817B2/example-1")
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
