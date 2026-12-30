"""Zoom lens, 12 elements, 3.4 to 32.68 mm, f/1.85 to 1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d10, d17, d22, d24
    1: (0.75, 17.41, 4.87, 3.05, 0.99972),
    2: (10.11, 8.05, 2.85, 5.07, 1.00003),
    3: (15.91, 2.25, 3.96, 3.96, 0.99485),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    14: (-5.69787, -0.000202379, 8.97051e-05, -5.10968e-05, -2.96881e-06, 2.875e-06, 1.87947e-07, -1.79586e-07, 1.82815e-08, 0.0, 0.0),
    16: (-0.97542, 0.0, -4.26309e-05, 0.0, 1.77999e-06, 0.0, -2.52921e-07, 0.0, 6.30167e-09, 0.0, 0.0),
    21: (-13.31234, 0.000105377, -0.000152853, -1.95178e-05, -5.05535e-09, 1.74791e-07, -2.69979e-08, -2.13306e-08, -5.63042e-09, -7.41125e-10, 8.0555e-11),
    22: (-0.29868, 9.61152e-05, -9.74627e-06, 4.7924e-06, -6.43473e-07, -3.32578e-07, -5.91915e-08, -6.17879e-09, -5.17864e-10, -1.80691e-10, -1.03807e-10),
}  # fmt: skip


def rows(d5, d10, d17, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (54.676, 1.15, 1.8466),  # 1
        (22.785, 5.2, 1.62041),
        (-126.687, 0.1, None),
        (20.215, 3.39, 1.7725),
        (62.146, d5, None),  # 5
        (150.196, 0.62, 1.88299),
        (6.084, 2.69, None),
        (-10.759, 0.61, 1.71299),
        (6.925, 2.42, 1.8466),
        (-161.925, d10, None),  # 10
        (INF, 1.18, None),
        (89.164, 1.39, 1.80517),
        (-40.898, 1.18, None),
        (-19.241, 1.1, 1.80348),
        (-206.845, 1.33, None),  # 15
        (11.588, 1.65, 1.51007),
        (24.137, d17, None),
        (20.754, 2.53, 1.48749),
        (-13.156, 0.64, 1.8466),
        (-114.106, 0.1, None),  # 20
        (19.11, 3.19, 1.51564),
        (-9.217, d22, None),
        (INF, 14.95, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7692862B2/table-9")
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
