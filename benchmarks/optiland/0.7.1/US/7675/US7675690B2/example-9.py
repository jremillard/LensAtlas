"""Zoom lens, 8 elements, 5.06 to 24.27 mm, f/3.37 to 4.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (0.67, 12.76, 2.81, 2.67),
    2: (4.57, 4.53, 8.3, 3.09),
    3: (15.91, 1.15, 8.66, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.41315e-05, 4.18374e-08, -9.02777e-10, 4.86502e-12),
    5: (0.005, 0.000404887, -6.53532e-06, 6.53892e-08, -1.64331e-10),
    6: (-0.124, -0.000171542, 1.45171e-05, -1.1757e-06, 1.72357e-08),
    10: (-0.078, -0.000330111, 4.86037e-05, 3.10752e-06, 9.9837e-07),
    11: (0.0, 0.00189564, 0.000106499, 6.77189e-06, 2.318e-06),
    15: (0.0, -7.77744e-05, 1.98878e-05, -7.24814e-07, 9.65808e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (99.053, 0.8, 2.0017),  # 1
        (36.64, 0.1, None),
        (23.602, 2.72, 1.76802),
        (-61.57, d4, None),
        (-18.955, 0.84, 1.816),  # 5
        (6.082, 2.15, None),
        (15.037, 1.72, 2.10227),
        (42.0, d8, None),
        (INF, 0.1, None),
        (4.594, 2.61, 1.58913),  # 10
        (-14.782, 0.1, None),
        (7.013, 1.29, 1.6779),
        (35.08, 0.8, 2.00069),
        (3.735, d14, None),
        (14.317, 2.07, 1.7433),  # 15
        (-56.567, d16, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7675690B2/example-9")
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
