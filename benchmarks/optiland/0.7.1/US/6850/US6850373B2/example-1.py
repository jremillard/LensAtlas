"""Zoom lens, 9 elements, 6.02091 to 17.98914 mm, f/2.8018 to 3.6847. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d10, d11, d14, d17, d21
    1: (13.81034, 1.59335, 1.39678, 6.18478, 5.2821, 1.3584),
    2: (7.49989, 7.88812, 4.73086, 5.032, 3.10678, 1.3584),
    3: (0.79781, 14.60612, 8.71101, 2.99514, 1.15795, 1.3584),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 1.2258e-05, 7.319e-07, -3.7784e-09),
    8: (0.0, -5.3259e-06, -6.4038e-07, 1.8252e-09),
    15: (0.0, -0.00015212, -5.5015e-06, 1.5406e-07),
}  # fmt: skip


def rows(d7, d10, d11, d14, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (41.8576, 1.1, 1.7432),  # 1
        (11.0536, 3.0, None),
        (INF, 12.5, 1.8061),
        (INF, 0.4, None),
        (45.371, 2.2, 1.8061),  # 5
        (-17.7512, 0.7, 1.51633),
        (14.3571, d7, None),
        (14.3503, 3.5, 1.7432),
        (-12.0, 0.7, 1.84666),
        (-45.8572, d10, None),  # 10
        (INF, d11, None),
        (-10.4621, 0.7, 1.48749),
        (8.567, 1.6, 1.8061),
        (26.4156, d14, None),
        (13.3825, 3.5, 1.7432),  # 15
        (-6.0, 0.7, 1.84666),
        (-14.5742, d17, None),
        (INF, 1.44, 1.54771),
        (INF, 0.8, None),
        (INF, 0.6, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6850373B2/example-1")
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
