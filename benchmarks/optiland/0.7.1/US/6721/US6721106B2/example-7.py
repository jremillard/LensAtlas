"""Zoom lens, 7 elements, 2.5 to 7.3 mm, f/2.37 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.13  # no value depends on it

POSITIONS = {  # d2, d6, d11, d15
    1: (3.085, 9.655, 1.576, 1.203836),
    2: (5.394, 3.023, 5.899, 1.202413),
    3: (3.085, 1.879, 9.351, 1.20193),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0011334, 8.339e-05, -2.4186e-05),
    4: (0.0, -0.0014398, -6.803e-05, -4.9071e-05),
    11: (0.0, 0.0043753, 0.00023651, 4.7406e-05),
    13: (0.0, 0.0035646, -4.2883e-05, 1.4875e-06),
}  # fmt: skip


def rows(d2, d6, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (16.241, 0.8, 1.7545),  # 1
        (5.499, d2, None),
        (23.072, 1.0, 1.5251),
        (3.156, 1.39, None),
        (5.079, 1.653, 1.84666),  # 5
        (7.886, d6, None),
        (INF, 0.6, None),
        (4.268, 3.824, 1.73299),
        (-5.71, 0.01, 1.514),
        (-5.71, 0.75, 1.84666),  # 10
        (27.698, d11, None),
        (-12.089, 2.546, 1.5251),
        (-4.51, 0.5, None),
        (INF, 3.4, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6721106B2/example-7")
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
