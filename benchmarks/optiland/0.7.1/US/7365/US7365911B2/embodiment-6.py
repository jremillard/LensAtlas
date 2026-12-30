"""Zoom lens, 11 elements, 6.41 to 30.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20, d22, d26
    1: (0.6, 10.658, 7.255, 6.224, 2.5, 0.606628),
    2: (5.73, 5.528, 4.087, 5.73, 6.163, 0.584493),
    3: (9.858, 1.4, 0.7, 1.565, 13.714, 0.620259),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -0.00019059, -3.3944e-06, 6.6947e-07, -4.0514e-08),
    20: (0.0, 0.00086687, 2.7388e-05, -9.373e-07, 8.113e-08),
    21: (0.0, -7.5464e-05, 1.1641e-05, -2.3219e-06, -3.6095e-08),
    22: (0.0, -2.6893e-05, 2.3259e-05, -2.667e-06, -8.7901e-08),
}  # fmt: skip


def rows(d8, d13, d16, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (99.277, 0.6, 1.84666),  # 1
        (16.919, 2.11, None),
        (INF, 12.29, 1.84666),
        (INF, 0.2, None),
        (37.906, 2.09, 1.497),  # 5
        (-21.81, 0.2, None),
        (16.823, 1.51, 1.66672),
        (138.932, d8, None),
        (-57.041, 0.5, 1.7725),
        (10.172, 0.96, None),  # 10
        (-25.719, 0.5, 1.7725),
        (7.756, 1.29, 1.92286),
        (26.436, d13, None),
        (INF, 0.6, None),
        (8.664, 1.12, 1.58913),  # 15
        (21.284, d16, None),
        (6.705, 1.35, 1.497),
        (11.939, 2.65, 1.84666),
        (5.04, 2.62, 1.58913),
        (-214.4, d20, None),  # 20
        (13.291, 1.2, 1.525),
        (8.031, d22, None),
        (INF, 1.48, 1.51633),
        (INF, 0.4, None),
        (INF, 0.5, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7365911B2/embodiment-6")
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
