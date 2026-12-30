"""Zoom lens, 8 elements, 36.502 to 102.011 mm, f/2.88 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16
    1: (28.79, 7.139002),
    2: (11.283, 17.35669),
    3: (0.8, 34.45399),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.911422, -1.1451e-05, -1.2433e-07, 3.36576e-10, -8.57986e-12),
    15: (-0.667695, -1.40886e-05, -1.98246e-08, -1.12206e-10, 3.42305e-13),
}  # fmt: skip


def rows(d4, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-85.106, 0.8, 1.883),  # 1
        (31.315, 1.255, None),
        (33.719, 4.06, 1.80518),
        (330.722, d4, None),
        (16.825, 6.246, 1.51728),  # 5
        (-57.088, 0.8, 1.84666),
        (-157.964, 2.681, None),
        (INF, 0.8, None),
        (27.315, 11.821, 1.48749),
        (-15.057, 0.1, None),  # 10
        (-14.726, 0.8, 1.883),
        (108.732, 11.787, None),
        (88.523, 2.853, 1.80518),
        (-82.355, 9.407, None),
        (-12.998, 0.8, 1.497),  # 15
        (-66.676, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-13")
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
