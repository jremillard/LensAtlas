"""Zoom lens, 8 elements, 28.8 to 81.6 mm, f/3.4 to 8.24. Optiland 0.7.1.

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
    1: (14.81, 11.08, 8.176194),
    2: (7.91, 3.38, 32.19266),
    3: (1.0, 2.5, 49.37288),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 7.57e-06, 1.33e-08, -3.82e-10, -2.99e-11),
    15: (0.0, -9.62e-06, -1.46e-07, 4.57e-10, -6.22e-12),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-83.96, 1.7, 1.7725),  # 1
        (20.24, 3.04, None),
        (25.12, 4.75, 1.69895),
        (180.77, d4, None),
        (34.03, 3.44, 1.51633),  # 5
        (-79.83, 0.15, None),
        (16.19, 4.63, 1.56384),
        (-430.5, 0.49, None),
        (-49.84, 5.0, 1.84666),
        (14.22, 0.28, None),  # 10
        (17.59, 3.77, 1.585),
        (-22.5, 1.0, None),
        (INF, d13, None),
        (-45.28, 3.23, 1.585),
        (-18.91, 4.06, None),  # 15
        (-12.77, 1.5, 1.71299),
        (-540.53, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289317A/example-7")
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
