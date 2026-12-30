"""Zoom lens, 4 elements, 5.472 to 16.492 mm, f/2.84 to 4.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d9
    1: (19.39, 8.11),
    2: (9.0, 11.3),
    3: (2.9, 16.96),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000925825, -2.08555e-05, 1.29524e-07),
    2: (0.0, -0.000175234, 6.3898e-05, -2.65816e-06),
    3: (0.0, -0.0015051, 3.91584e-05, -3.01945e-07),
    4: (0.0, -0.00101332, 1.61802e-05, 1.03e-07),
    6: (0.0, -0.00079842, -1.86068e-05, -2.94687e-06),
    7: (0.0, 0.00217134, -0.00033653, 2.23456e-05),
    8: (0.0, 0.00399355, -0.000287967, 1.70044e-05),
    9: (0.0, 0.00540085, -1.35135e-05, 3.54182e-05),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (742.482, 1.2, 1.883),  # 1
        (5.785, 1.66, None),
        (7.599, 1.88, 1.84666),
        (16.421, d4, None),
        (INF, 0.8, None),  # 5
        (4.194, 3.18, 1.497),
        (-20.581, 0.0, None),
        (13.506, 0.8, 1.84666),
        (6.472, d9, None),
        (INF, 1.44, 1.54771),  # 10
        (INF, 0.8, None),
        (INF, 0.8, 1.51633),
        (INF, 1.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212242B2/example-6")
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
