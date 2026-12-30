"""Zoom lens, 9 elements, 3.76 to 10.834 mm, f/2.55 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.19  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (18.8, 0.8, 2.64),
    2: (7.81, 6.85, 1.2),
    3: (1.8, 14.09, 0.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.688, -0.000133236, -2.28141e-06, -1.99065e-16, -6.74877e-10),
    8: (-0.001, -0.000119858, -1.5506e-07, -1.4768e-07, 1.71581e-09),
    17: (0.001, -0.00065916, -4.38111e-09, -2.00709e-09, 2.22153e-16),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (53.863, 0.8, 1.58913),  # 1
        (8.727, 3.23, None),
        (13.958, 0.8, 1.58913),
        (5.417, 3.5, None),
        (10.862, 2.9, 1.84666),  # 5
        (16.667, d6, None),
        (INF, 1.6, None),
        (32.314, 1.29, 1.801),
        (-39.109, 0.1, None),
        (6.376, 2.11, 1.7859),  # 10
        (263.101, 0.75, 1.84666),
        (5.345, 1.61, None),
        (-205.936, 1.55, 1.48749),
        (-10.013, d14, None),
        (26.276, 1.68, 1.497),  # 15
        (37.524, d16, None),
        (-77283.543, 2.36, 1.497),
        (-10.224, 1.0, None),
        (INF, 0.8, 1.51633),
        (INF, 1.44, 1.54771),  # 20
        (INF, 0.5, None),
        (INF, 0.7, 1.51633),
        (INF, 1.2, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6862408B2/example-1")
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
