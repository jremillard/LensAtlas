"""Zoom lens, 5 elements, 5.96 to 16.64 mm, f/3.13 to 5.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (12.66, 9.5),
    2: (5.55, 13.08),
    3: (1.37, 18.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.704, 0.000210637, 1.07255e-06, -3.7175e-08, 5.72629e-09),
    6: (-3.13, 0.00408852, -0.000144925, 1.73649e-06, 7.90457e-07),
    9: (-10.672, 0.00303679, 0.000153844, -7.79567e-05, 1.49615e-05),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (37.691, 1.2, 1.804),  # 1
        (4.393, 2.33, None),
        (8.294, 1.62, 1.84666),
        (16.326, d4, None),
        (INF, -0.26, None),  # 5
        (4.567, 3.01, 1.497),
        (66.799, 1.67, 1.92286),
        (13.949, 1.11, 1.51603),
        (-32.135, d9, None),
        (INF, 0.76, 1.54771),  # 10
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7405889B2/example-15")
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
