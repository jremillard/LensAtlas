"""Zoom lens, 9 elements, 39.2 to 174.48 mm, f/5.76 to 13.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.35, 12.75, 9.75484),
    2: (9.76, 5.34, 35.019188),
    3: (14.21, 0.9, 86.884202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (1.18363e-07, 5.5501e-05, 3.08495e-07, -9.39367e-09, 1.14901e-10),
    15: (-1.60824e-07, -9.20055e-05, -3.71847e-07, 7.86843e-10, -5.77324e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-35.689, 0.9, 1.805181),  # 1
        (-56.236, 0.15, None),
        (21.872, 2.7, 1.48749),
        (-106.884, d4, None),
        (-22.591, 0.8, 1.800999),  # 5
        (88.749, 1.8, 1.84666),
        (-27.877, 1.32, None),
        (-35.528, 2.2, 1.51633),
        (-9.968, 0.8, 1.834),
        (-31.609, 1.48, None),  # 10
        (INF, 1.2, None),
        (68.985, 3.1, 1.51948),
        (-13.819, d13, None),
        (-57.289, 2.7, 1.58306),
        (-30.479, 2.73, None),  # 15
        (-10.654, 1.2, 1.651597),
        (225.539, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6940663B2/example-3")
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
