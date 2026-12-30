"""Zoom lens, 9 elements, 39.13 to 174.73 mm, f/5.76 to 13.18. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d13, d17
    1: (2.35, 1.02, 12.75, 9.785357),
    2: (10.0, 0.9, 5.23, 35.0223),
    3: (13.76, 1.54, 0.82, 87.15005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 5.72717e-05, 2.84551e-07, -9.50949e-09, 1.14519e-10),
    15: (0.0, -9.52128e-05, -3.93955e-07, 7.34778e-10, -5.70709e-11),
}  # fmt: skip


def rows(d4, d7, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-33.851, 0.9, 1.805181),  # 1
        (-53.249, 0.15, None),
        (21.532, 2.7, 1.48749),
        (-95.618, d4, None),
        (-22.243, 0.8, 1.800999),  # 5
        (84.168, 1.8, 1.84666),
        (-28.535, d7, None),
        (-34.916, 2.2, 1.51633),
        (-10.225, 0.8, 1.834),
        (-31.256, 1.48, None),  # 10
        (INF, 1.2, None),
        (60.753, 3.1, 1.51948),
        (-14.243, d13, None),
        (-56.334, 2.7, 1.58306),
        (-29.802, 2.73, None),  # 15
        (-10.581, 1.2, 1.651597),
        (220.776, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6940663B2/example-1")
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
