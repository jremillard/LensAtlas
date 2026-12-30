"""Zoom lens, 12 elements, 5.944 to 16.941 mm, f/3.391 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d15, d20, d22, d26
    1: (5.51, 0.624, 5.882, 3.854, 1.916, 0.509668),
    2: (3.162, 2.973, 3.534, 2.145, 5.973, 0.512496),
    3: (0.5, 5.635, 0.872, 1.5, 9.28, 0.506883),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000319946, -5.88319e-06, 4.51498e-08, -4.0197e-09),
    16: (0.0, -0.000300499, -4.55811e-06, 3.9936e-07, -1.25251e-08),
    21: (0.0, 0.000124801, 1.72332e-05, 1.78258e-07, 0.0),
    22: (0.0, 0.000433081, 1.12608e-05, 5.2685e-07, 0.0),
    23: (0.0, -7.58543e-05, 1.57758e-06, -1.20798e-08, 0.0),
}  # fmt: skip


def rows(d4, d9, d15, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (229.806, 0.7, 1.7725),  # 1
        (6.778, 2.135, None),
        (INF, 6.5, 1.84666),
        (INF, d4, None),
        (33.843, 1.418, 1.497),  # 5
        (-16.373, 0.1, None),
        (12.132, 0.6, 1.84666),
        (7.156, 1.735, 1.883),
        (-2996.718, d9, None),
        (-22.565, 0.6, 1.883),  # 10
        (12.154, 0.457, None),
        (-61.674, 1.246, 1.84666),
        (-5.268, 0.6, 1.883),
        (-144.617, 0.3, None),
        (INF, d15, None),  # 15
        (13.365, 2.358, 1.58913),
        (-9.246, 0.1, None),
        (21.588, 2.209, 1.497),
        (-8.786, 0.6, 1.84666),
        (-57.721, d20, None),  # 20
        (64.262, 0.866, 1.6028),
        (7.989, d22, None),
        (66.32, 2.21, 1.6028),
        (-11.931, 3.879, None),
        (INF, 1.1, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7369322B2/example-2")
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
