"""Zoom lens, 12 elements, 4.32 to 41.99 mm, f/1.65 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d12, d19, d22, d24
    1: (0.95, 20.15, 3.38, 3.34, 1.791802),
    2: (3.69, 17.4, 2.86, 3.87, 1.789036),
    3: (14.69, 6.4, 1.1, 5.63, 1.78933),
    4: (19.27, 1.82, 4.03, 2.7, 1.797498),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-1.4116, 2.7609e-05, -8.5019e-07, 3.619e-08, -4.3523e-10),
    20: (1.868, -0.00012375, -2.0008e-06, 9.8823e-08, -3.1643e-09),
}  # fmt: skip


def rows(d5, d12, d19, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (45.339, 1.4, 1.84666),  # 1
        (25.277, 7.15, 1.48749),
        (-143.743, 0.2, None),
        (21.093, 3.63, 1.7725),
        (55.734, d5, None),  # 5
        (116.971, 0.6, 1.84666),
        (5.139, 2.49, None),
        (-18.998, 0.5, 1.83481),
        (35.255, 0.46, None),
        (10.708, 2.74, 1.84666),  # 10
        (-13.62, 0.5, 1.48749),
        (13.402, d12, None),
        (INF, 3.3, None),
        (12.95, 2.02, 1.7433),
        (1012.66, 4.45, None),  # 15
        (18.159, 0.5, 1.84666),
        (7.41, 2.59, 1.48749),
        (-123.906, 1.19, None),
        (INF, d19, None),
        (12.94, 2.5, 1.7433),  # 20
        (-16.087, 0.5, 1.84666),
        (-250.473, d22, None),
        (INF, 3.6, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606202B2/example-3")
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
print(json.dumps(out))
