"""Zoom lens, 11 elements, 5.931 to 60.987 mm, f/2.8 to 3.84. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d11, d16, d20
    1: (0.96, 23.14, 5.11, 3.71, 7.72),
    2: (12.95, 10.29, 3.09, 4.52, 9.58),
    3: (22.13, 2.16, 0.85, 12.67, 3.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.272, 0.000164696, 5.95729e-06, 0.0),
    13: (4.704, 0.000252026, 5.36009e-06, 7.74646e-08),
    19: (-0.077, -0.000184173, -2.87066e-06, -1.53198e-07),
    20: (2.056, 0.00020438, 9.6648e-08, -2.09575e-07),
}  # fmt: skip


def rows(d5, d10, d11, d16, d20):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (44.766, 1.15, 1.84666),  # 1
        (24.377, 5.76, 1.6968),
        (140.541, 0.1, None),
        (28.504, 3.36, 1.741),
        (81.346, d5, None),  # 5
        (54.614, 1.15, 1.816),
        (8.27, 4.64, None),
        (-35.87, 0.77, 1.72),
        (10.497, 2.88, 1.84666),
        (117.037, d10, None),  # 10
        (INF, d11, None),
        (12.956, 1.73, 1.6935),
        (1112.783, 0.1, None),
        (8.935, 1.71, 1.816),
        (19.928, 0.77, 1.84666),  # 15
        (7.568, d16, None),
        (-16.047, 0.84, 1.80518),
        (291.528, 0.1, None),
        (14.993, 2.49, 1.6935),
        (-14.169, d20, None),  # 20
        (INF, 3.5, 1.51633),
        (INF, 1.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587281B2/embodiment-6")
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
