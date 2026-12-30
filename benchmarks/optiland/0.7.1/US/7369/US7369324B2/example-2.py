"""Zoom lens, 10 elements, 18.5 to 53 mm, f/3.56 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20
    1: (35.21308, 6.37801, 10.89301, 38.800195),
    2: (13.70062, 11.40945, 4.85577, 51.491536),
    3: (2.0, 11.8345, 2.0, 75.448154),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    2: (-0.3524, 1.1728e-06, -5.1866e-06, 3.3694e-06, -3.3543e-07, 0.0, 1.5349e-09, 0.0, -5.242e-12, 0.0, 9.3297e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (32.5866, 2.0, 1.733997),  # 1
        (13.4045, 11.8238, None),
        (-504.9226, 2.0, 1.696797),
        (39.4937, 0.2, None),
        (25.1012, 3.5863, 1.84666),  # 5
        (50.2027, d6, None),
        (-360.943, 1.7862, 1.531717),
        (-31.7692, 0.2612, None),
        (23.8487, 2.8422, 1.567322),
        (-33.4431, 1.1, 1.84666),  # 10
        (221.2217, d11, None),
        (INF, 1.5, None),
        (-62.3107, 1.1, 1.48749),
        (39.3483, d14, None),
        (-138.0346, 2.452, 1.51633),  # 15
        (-30.9832, 0.2, None),
        (159.2719, 3.853, 1.563839),
        (-26.2989, 0.8112, None),
        (-21.5719, 1.2, 1.84666),
        (-30.5941, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7369324B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
