"""Zoom lens, 4 elements, 36.2 to 77.5 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (13.968, 10.00711),
    2: (7.95, 27.56421),
    3: (3.85, 53.16843),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.04549, -0.00036511, -5.5737e-06, 1.0614e-07, 1.3568e-09, -1.2031e-09, -4.8998e-11, -4.4352e-12, -4.0059e-13, -3.7045e-14),
    2: (0.297, -0.00029932, -4.1555e-06, 8.3528e-07, 1.0008e-07, 7.4052e-09, 5.0208e-11, 1.5672e-12, -5.6148e-14, -1.7952e-14),
    4: (0.2069, 3.4345e-05, -3.6562e-07, 1.534e-07, 2.5656e-08, 2.3567e-09, 6.2535e-11, 3.7394e-12, 1.6968e-13, 1.744e-15),
    5: (-0.02813, 8.1203e-05, -4.5223e-06, 6.4148e-07, 4.4672e-08, -1.8322e-09, -2.3925e-11, 3.8308e-13, 4.1811e-13, 7.904e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (28.708, 2.3, 1.5834),  # 1
        (12.092, 3.819, None),
        (34.481, 4.2, 1.493),
        (-10.838, d4, None),
        (-29.336, 3.68, 1.493),  # 5
        (-20.652, 4.768, None),
        (-10.486, 1.0, 1.72),
        (-31.8, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6088534A/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
