"""Zoom lens, 6 elements, 5.2 to 14.4 mm, f/2.9 to 5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d13
    1: (13.11, 4.82, 0.8751171),
    2: (6.44, 8.52, 0.8801994),
    3: (2.39, 14.74, 0.8933076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.282695, -0.0002826525, 1.971951e-05, -5.887686e-07, 7.72451e-09),
    2: (-1.78009, 0.001803997, -4.271172e-06, 6.618535e-07, -1.738877e-08),
    9: (1.510877, -0.001615613, -0.0003162416, -3.309882e-05, -1.462002e-07),
    10: (-3.834706, 0.006604927, -0.0002519868, -2.436108e-05, -1.082942e-07),
}  # fmt: skip


def rows(d4, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (55.1184, 1.0, 1.80348),  # 1
        (4.1, 1.4, None),
        (7.0428, 2.19, 1.84666),
        (19.3593, d4, None),
        (INF, 0.5, None),  # 5
        (5.437, 2.99, 1.7725),
        (-5.437, 0.56, 1.72151),
        (9.8887, 0.45, None),
        (5.7325, 1.0, 1.50869),
        (5.3643, d10, None),  # 10
        (20.8289, 1.7, 1.50869),
        (-18.5391, 2.98, None),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785057B2/embodiment-1")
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
