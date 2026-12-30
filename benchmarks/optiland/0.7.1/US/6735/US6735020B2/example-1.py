"""Zoom lens, 8 elements, 5.38 to 10.79 mm, f/2.6 to 4. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d13, d15
    1: (7.66, 1.9, 3.98, 1.010369),
    2: (4.7, 7.53, 2.7, 1.016545),
    3: (2.07, 12.77, 1.82, 1.015971),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.00599, 0.000678632, 1.10721e-05, -1.48659e-06, 1.82326e-07, -7.74158e-09),
    6: (-1.08624, 0.00210302, 4.97777e-05, 3.10005e-06, 0.0, 0.0),
    12: (0.0, -0.000519269, 9.18414e-05, -7.03831e-06, 2.06886e-07, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (34.243, 1.2, 1.8061),  # 1
        (3.571, 1.1, None),
        (6.713, 2.0, 1.84666),
        (30.266, d4, None),
        (INF, 0.8, None),  # 5
        (3.324, 1.8, 1.49171),
        (12.692, 0.5, 1.58306),
        (3.419, 0.68, None),
        (21.534, 0.6, 1.58306),
        (6.695, 1.6, 1.6968),  # 10
        (-12.444, d11, None),
        (9.015, 1.5, 1.49171),
        (800.264, d13, None),
        (INF, 2.8, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6735020B2/example-1")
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
