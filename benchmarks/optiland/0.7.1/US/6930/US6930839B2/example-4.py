"""Zoom lens, 6 elements, 6 to 17.3 mm, f/2.95 to 4.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.3  # no value depends on it

POSITIONS = {  # d2, d7, d9, d13, d15
    1: (22.102, 3.742, 1.0, 2.55, 1.099996),
    2: (8.977, 4.916, 6.985, 2.46, 1.100441),
    3: (3.301, 4.596, 16.317, 1.116, 1.100236),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00075826, 3.4105e-05, -5.0991e-07, 2.5871e-09),
    2: (0.0, -0.0010941, 2.6338e-05, 5.1284e-07, -1.6952e-08),
    6: (0.0, -0.00031416, 9.3704e-06, 4.3331e-06, -3.4297e-07),
    7: (0.0, 0.00055006, 4.3702e-05, 2.9782e-06, -2.6895e-07),
    13: (0.0, 0.00055321, -2.3535e-05, 1.122e-06, -9.3429e-09),
}  # fmt: skip


def rows(d2, d7, d9, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-180.565, 1.0, 1.4931),  # 1
        (8.101, d2, None),
        (INF, 0.6, None),
        (6.286, 2.725, 1.74159),
        (-29.861, 1.3, None),  # 5
        (-11.145, 1.0, 1.84666),
        (10.004, d7, None),
        (21.104, 2.414, 1.80513),
        (-20.523, d9, None),
        (10.089, 3.566, 1.48749),  # 10
        (-8.086, 0.1, None),
        (-7.873, 0.8, 1.5834),
        (25.439, d13, None),
        (INF, 2.0, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6930839B2/example-4")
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
