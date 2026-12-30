"""Zoom lens, 8 elements, 6.61 to 31.75 mm, f/3.41 to 4.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d15, d17
    1: (0.788, 9.864, 2.354, 4.257),
    2: (2.232, 7.392, 7.289, 3.532),
    3: (6.973, 4.459, 8.263, 4.215),
    4: (9.211, 2.556, 8.516, 4.56),
    5: (11.312, 1.5, 10.559, 2.497),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.30559e-06, -1.00105e-08, 0.0, 0.0),
    4: (0.0, 2.5674e-05, -3.85836e-08, -5.49885e-10, 1.58584e-11),
    5: (0.0, 9.26214e-05, 1.46075e-05, -5.55617e-07, 7.56943e-09),
    6: (-0.506, -0.000289325, 2.96203e-05, -7.14232e-07, 1.38028e-08),
    10: (0.173, -0.00132851, 2.46293e-05, -3.40819e-06, 7.87783e-08),
    11: (0.0, 0.000776003, 3.28829e-05, 0.0, 0.0),
    16: (2.34, 0.000121657, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (16.844, 0.8, 1.92286),  # 1
        (12.784, 0.102, None),
        (12.17, 3.35, 1.58913),
        (-80.304, d4, None),
        (-21.251, 0.8, 1.8061),  # 5
        (4.237, 1.128, None),
        (6.732, 1.8, 1.92286),
        (13.803, d8, None),
        (INF, 0.1, None),
        (5.271, 1.9, 1.58313),  # 10
        (-12.812, 0.162, None),
        (17.207, 1.7, 1.816),
        (-5.54, 0.7, 1.6668),
        (3.652, 0.8, None),
        (INF, d15, None),  # 15
        (16.176, 2.2, 1.58913),
        (-21.83, d17, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.59, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7764438B2/example-4")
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
