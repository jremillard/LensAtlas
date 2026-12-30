"""Zoom lens, 14 elements, 22.5 to 215 mm, f/4.6 to 7.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d27
    1: (1.5, 18.12, 5.2, 6.9, 19.06279),
    2: (21.164, 9.035, 0.3, 4.2, 43.745175),
    3: (38.275, 0.64, 2.3, 1.0, 67.544052),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.3261e-06, 1.1163e-07, -9.4297e-10, 5.7111e-12, -9.6401e-15),
    19: (0.0, -3.3561e-05, 2.6571e-07, 1.8814e-09, -1.4421e-11, -2.0564e-13),
    20: (0.0, 6.1248e-05, 5.1788e-07, 2.6805e-10, 8.7543e-12, 1.3816e-13),
    24: (0.0, -4.5735e-05, -7.0644e-07, -9.6104e-09, 8.1287e-12, -1.2447e-13),
    25: (0.0, -2.0677e-05, -6.3779e-07, -3.1028e-09, -6.1797e-11, 6.0736e-13),
}  # fmt: skip


def rows(d5, d13, d20, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (99.85, 1.4, 1.8335),  # 1
        (66.007, 6.65, 1.4931),
        (-324.044, 0.05, None),
        (37.853, 4.65, 1.4931),
        (113.497, d5, None),  # 5
        (113.497, 1.0, 1.7725),
        (14.386, 3.85, None),
        (-128.317, 0.9, 1.7725),
        (48.102, 0.1, None),
        (17.537, 2.65, 1.8335),  # 10
        (91.026, 2.05, None),
        (-19.674, 0.8, 1.7545),
        (2814.206, d13, None),
        (INF, 0.8, None),
        (12.833, 5.2, 1.4931),  # 15
        (-36.119, 0.05, None),
        (16.015, 3.2, 1.4931),
        (45.034, 1.5, None),
        (-21.406, 0.9, 1.834),
        (52.995, d20, None),  # 20
        (36.567, 3.4, 1.48749),
        (-16.529, 0.9, 1.8335),
        (-19.728, d23, None),
        (-292.342, 2.6, 1.84666),
        (-40.069, 0.8, None),  # 25
        (-22.229, 1.2, 1.7545),
        (204.433, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5872659A/embodiment-1")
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
