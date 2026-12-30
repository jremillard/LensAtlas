"""Zoom lens, 6 elements, 6.2 to 18.6 mm, f/2.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (11.82, 3.16, 2.79, 0.594924),
    2: (5.86, 9.09, 1.45, 0.587616),
    3: (1.1, 15.65, 1.2, 0.591023),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00052269, -4.2503e-05, 5.0832e-06, -1.145e-07),
    4: (0.0, -0.00079482, -2.7071e-05, 4.9025e-06, -1.3072e-07),
    6: (-1.0, 3.4319e-05, 2.8975e-05, -3.0644e-06, 0.0),
    7: (0.0, 8.7116e-05, 2.8503e-05, -4.2102e-06, 0.0),
    11: (0.0, -0.00084776, 3.4311e-05, -4.0988e-07, -5.3036e-09),
    12: (0.0, -0.0007177, 3.0467e-05, -2.8829e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (143.227, 0.7, 1.6968),  # 1
        (7.384, 1.15, None),
        (14.744, 1.67, 1.632),
        (42.36, d4, None),
        (INF, 0.6, None),  # 5
        (6.095, 1.4, 1.7725),
        (-150.295, 0.1, None),
        (7.871, 1.5, 1.83481),
        (-13.316, 0.9, 1.74),
        (3.244, d10, None),  # 10
        (21.0, 2.0, 1.54358),
        (-11.095, d12, None),
        (INF, 0.5, 1.51633),
        (INF, 0.51, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7808720B2/embodiment-5")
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
