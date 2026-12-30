"""Zoom lens, 6 elements, 5.4 to 10.8 mm, f/2.8 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d10, d16
    1: (8.68, 3.63, 1.057962),
    2: (5.72, 5.39, 1.058985),
    3: (2.21, 9.59, 1.047444),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.0005665, 1.5992e-06, -8.1846e-07),
    6: (0.0, -0.0013781, -2.4555e-05, 0.0),
    12: (0.0, 0.00054022, -8.9341e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (100.0, 1.0, 1.7725),  # 1
        (5.042, 1.81, None),
        (17.702, 1.8, 1.80518),
        (-743.297, d4, None),
        (INF, 0.67, None),  # 5
        (5.251, 1.79, 1.58913),
        (-12.603, 0.2, None),
        (6.893, 1.35, 1.83481),
        (13.571, 0.8, 1.84666),
        (3.252, d10, None),  # 10
        (33.574, 2.05, 1.58913),
        (-10.021, 1.0, None),
        (INF, 1.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6917476B2/embodiment-2")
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
