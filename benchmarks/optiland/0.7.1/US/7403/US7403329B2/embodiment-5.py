"""Zoom lens, 8 elements, 6.002 to 14.5 mm, f/2.83 to 4.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.3  # no value depends on it

POSITIONS = {  # d8, d14, d16, d21
    1: (14.54324, 1.99997, 5.56252, 2.64284),
    2: (7.74846, 7.53021, 6.84013, 2.62311),
    3: (1.50004, 5.90077, 14.70483, 2.64285),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00036707, 3.8769e-06, -1.3374e-07),
    10: (0.0, -0.00023323, -8.7577e-07, -3.8688e-08),
    17: (0.0, -0.0002478, 1.122e-05, -3.8744e-07),
}  # fmt: skip


def rows(d8, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (16.0621, 1.2, 1.8061),  # 1
        (8.3645, 2.9, None),
        (INF, 12.5, 1.7859),
        (INF, 0.41, None),
        (-31.2818, 1.0, 1.8061),  # 5
        (8.7365, 1.0, None),
        (14.3899, 1.82, 1.71736),
        (-24.1035, d8, None),
        (INF, 1.0, None),
        (8.7325, 2.3, 1.8061),  # 10
        (-33.283, 0.15, None),
        (15.6487, 2.7, 1.6935),
        (-15.0, 0.8, 1.80518),
        (5.4464, d14, None),
        (16.098, 1.6, 1.48749),  # 15
        (189.4865, d16, None),
        (18.7236, 1.5, 1.6935),
        (INF, 0.6, 1.6935),
        (INF, 0.8, None),
        (INF, 0.6, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7403329B2/embodiment-5")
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
