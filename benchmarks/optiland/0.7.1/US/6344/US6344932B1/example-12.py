"""Zoom lens, 12 elements, 1 to 9.67 mm, f/1.66 to 2.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d18, d22
    1: (0.14, 2.55, 1.35, 0.61, 0.7932528),
    2: (1.94, 0.75, 0.62, 1.34, 0.778544),
    3: (2.28, 0.41, 1.42, 0.54, 0.7929029),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-3.84075, -0.2266, -0.0847209, 0.817709, 1.22051, -6.42821),
    13: (-1.56685, 0.0248801, 0.00158914, -0.00208932, 0.00165441, 0.0),
    14: (2.93617, 0.0183007, 0.00875775, -0.00987352, 0.0045953, 0.0),
    17: (-12.5951, 0.125462, -0.104111, -0.017842, 0.137751, -0.0932434),
}  # fmt: skip


def rows(d5, d11, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (6.549, 0.19, 1.84666),  # 1
        (3.399, 1.01, 1.696797),
        (-103.267, 0.05, None),
        (3.12, 0.65, 1.696797),
        (8.39, d5, None),  # 5
        (7.257, 0.14, 1.882997),
        (1.026, 0.45, None),
        (-1.164, 0.22, 1.58913),
        (1.548, 0.06, None),
        (1.864, 0.36, 1.84666),  # 10
        (33.249, d11, None),
        (INF, 0.22, None),
        (1.374, 0.89, 1.583126),
        (-5.165, 0.04, None),
        (1.981, 0.15, 1.92286),  # 15
        (1.225, d16, None),
        (2.137, 0.5, 1.496999),
        (-5.015, d18, None),
        (INF, 0.44, 1.5168),
        (INF, 0.18, 1.55232),  # 20
        (INF, 0.21, 1.55671),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344932B1/example-12")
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
