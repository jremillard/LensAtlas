"""Zoom lens, 9 elements, 4.024 to 8.3337 mm, f/2.8489 to 3.8306. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d22
    1: (0.99933, 7.02438, 6.65081, 1.22479, 1.19883, 1.0),
    2: (3.8447, 4.18365, 4.06962, 3.79651, 1.20089, 1.0),
    3: (6.72373, 1.29993, 1.2997, 6.57608, 1.19879, 1.0),
    4: (2.42177, 5.59999, 5.42883, 2.45769, 1.19859, 1.0),
    5: (5.47994, 2.54796, 2.97137, 4.88282, 1.20212, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0013911, -1.8577e-05, 2.8434e-07),
    3: (0.0, -0.00064429, 3.6455e-06, -2.1185e-08),
    5: (0.0, 0.0013672, 8.9594e-06, -1.6235e-06),
    6: (0.0, 0.00036245, 6.7383e-05, -5.6459e-06),
    10: (0.0, -0.00074708, -1.5948e-05, -1.5411e-06),
    11: (0.0, -0.00015349, -1.8657e-05, -6.1411e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-7.3888, 7.7, 1.84666),  # 1
        (INF, 0.15, None),
        (9.276, 2.5, 1.81474),
        (-27.0079, d4, None),
        (-7.5903, 0.8, 1.7432),  # 5
        (8.4809, 0.6, None),
        (15.7026, 1.6, 1.84666),
        (-40.5377, d8, None),
        (INF, d9, None),
        (8.9882, 4.0001, 1.6935),  # 10
        (-9.7388, 0.15, None),
        (11.3104, 2.0743, 1.56384),
        (-16.6974, 0.7, 1.84666),
        (5.0192, d14, None),
        (9.3843, 1.8, 1.48749),  # 15
        (187.5375, d16, None),
        (9.3972, 1.6, 1.68893),
        (24.2276, 0.7, None),
        (INF, 1.4, 1.51633),
        (INF, 0.6, None),  # 20
        (INF, 0.6, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995922B2/embodiment-1")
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
