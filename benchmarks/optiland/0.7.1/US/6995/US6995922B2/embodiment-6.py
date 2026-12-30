"""Zoom lens, 8 elements, 5.1516 to 14.6001 mm, f/2.8363 to 4.8273. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d20
    1: (1.2993, 6.23846, 6.70978, 3.72065, 1.30126, 0.89927),
    2: (3.65215, 3.88535, 3.34865, 7.35014, 1.03221, 0.89861),
    3: (6.63822, 0.8996, 0.99969, 10.17139, 0.56066, 0.8985),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0021326, -3.7377e-05, 7.9883e-07),
    3: (0.0, -0.0010134, 4.7985e-06, -1.5827e-07),
    5: (0.0, 0.00052064, 5.5598e-06, -3.2808e-06),
    6: (0.0, -0.00013075, 3.8243e-05, -8.669e-06),
    10: (0.0, -0.00036414, 1.0886e-05, -1.5741e-06),
    11: (0.0, 0.00040592, 1.8858e-05, -1.9277e-06),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-6.4061, 7.7, 1.68893),  # 1
        (INF, 0.15, None),
        (6.823, 2.5, 1.6935),
        (-75.6278, d4, None),
        (-12.3367, 0.8, 1.7432),  # 5
        (6.2521, 0.6, None),
        (8.9494, 1.5, 1.84666),
        (48.082, d8, None),
        (INF, d9, None),
        (5.8322, 2.2, 1.6935),  # 10
        (-30.5807, 0.15, None),
        (6.9491, 1.9, 1.58913),
        (35.0, 0.6, 1.84666),
        (3.3853, d14, None),
        (7.5994, 2.7, 1.48749),  # 15
        (-15.2711, d16, None),
        (INF, 0.93, 1.54771),
        (INF, 0.7, None),
        (INF, 0.7, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995922B2/embodiment-6")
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
