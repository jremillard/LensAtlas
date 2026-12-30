"""Zoom lens, 6 elements, 5.2 to 9.06 mm, f/2.8 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (7.89, 4.85, 2.21, 1.000915),
    2: (4.6, 9.05, 1.2, 1.001282),
    3: (2.13, 11.63, 1.81, 0.998262),
    4: (6.21, 7.15, 1.5, 1.003001),
    5: (3.26, 10.55, 1.3, 0.992124),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.99993, 0.00100175, 1.62461e-05, -3.70217e-07),
    6: (0.796803, -0.00138408, -4.51331e-05, -6.60254e-06),
    10: (7.69796, 0.00106613, 7.42392e-05, 2.58556e-06),
    11: (0.0, -0.000451399, 2.67697e-06, -3.21647e-07),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (110.72, 1.2, 1.7725),  # 1
        (3.41, 1.02, None),
        (5.803, 2.0, 1.80518),
        (18.549, d4, None),
        (INF, 0.5, None),  # 5
        (4.856, 1.9, 1.7725),
        (-9.078, 0.5, 1.71736),
        (5.069, 0.42, None),
        (19.306, 1.6, 1.6968),
        (-14.532, d10, None),  # 10
        (508.66, 1.5, 1.6968),
        (-13.714, d12, None),
        (INF, 2.7, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7113347B2/example-7")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
