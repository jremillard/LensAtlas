"""Zoom lens, 8 elements, 8 to 22.2 mm, f/2.7 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.4  # no value depends on it

POSITIONS = {  # d6, d12, d14, d16
    1: (17.19, 5.17, 4.12, -0.006225406),
    2: (7.84, 11.29, 3.67, -0.007968127),
    3: (2.49, 20.31, 3.01, -0.01928361),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.0002588, -2.03e-06, 0.0),
    9: (0.0, 0.00021482, 0.0, 0.0),
    13: (0.0, 0.00040156, -5.7537e-06, 3.7127e-08),
    14: (0.0, 0.00054638, -7.2888e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (29.268, 0.9, 1.883),  # 1
        (9.806, 1.74, None),
        (123.872, 0.9, 1.883),
        (17.456, 1.62, None),
        (14.55, 1.8, 1.84666),  # 5
        (55.59, d6, None),
        (INF, 1.0, None),
        (8.556, 2.75, 1.6935),
        (-21.441, 0.2, None),
        (25.907, 2.74, 1.834),  # 10
        (-6.963, 1.44, 1.72825),
        (5.084, d12, None),
        (34.734, 2.78, 1.58913),
        (-21.73, d14, None),
        (INF, 2.7, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597513B2/embodiment-3")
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
