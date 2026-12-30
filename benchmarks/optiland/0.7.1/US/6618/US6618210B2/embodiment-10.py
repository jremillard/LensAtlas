"""Zoom lens, 8 elements, 4.33 to 13.1 mm, f/2.86 to 4.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.21  # no value depends on it

POSITIONS = {  # d6, d14, d16, d21
    1: (13.81397, 2.20675, 1.59012, 1.6529),
    2: (4.20997, 4.44595, 4.5296, 1.5224),
    3: (1.28197, 9.13211, 6.08009, 1.45),
    4: (13.81397, 1.70301, 2.09386, 1.6529),
    5: (4.20997, 3.03065, 5.94491, 1.5223),
    6: (1.28197, 6.40508, 8.80712, 1.45),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00062517, 2.2895e-06, 4.3661e-08),
    8: (0.0, -5.335e-05, 4.1213e-07, -8.8818e-07),
    13: (0.0, -0.0022384, -6.437e-05, -3.7447e-07),
}  # fmt: skip


def rows(d6, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (34.5719, 2.0, 1.5254),  # 1
        (39.2868, 1.3, None),
        (-20.0546, 1.0, 1.63854),
        (5.2, 3.5745, None),
        (9.3216, 1.4617, 1.80518),  # 5
        (14.0641, d6, None),
        (INF, 0.0, None),
        (4.4179, 0.8, 1.5254),
        (4.0737, 0.6355, None),
        (5.5, 2.0, 1.7725),  # 10
        (-12.8, 0.8, 1.80809),
        (23.4461, 1.4502, None),
        (6.0905, 1.0, 1.5254),
        (5.0127, d14, None),
        (-94.6826, 1.4, 1.51633),  # 15
        (-14.1789, d16, None),
        (INF, 0.8, 1.51633),
        (INF, 1.36, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618210B2/embodiment-10")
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
