"""Zoom projection lens, 13 elements, 15.94 to 30.92 mm, f/2.29 to 3.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d21, d25
    1: (19.93, 34.02, 0.4988167),
    2: (6.85, 48.1, 0.506402),
    3: (1.0, 60.33, 0.5054338),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-5.59066, 5.06291e-05, -5.42667e-08, 4.96476e-10, -1.57532e-12, 4.85174e-15),
    16: (80.632, 4.60826e-05, 1.33836e-08, 2.38822e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (32.211, 2.0, 1.80139),  # 1
        (12.73, 5.7, None),
        (-66.233, 8.01, 1.7725),
        (34.234, 5.73, 1.80518),
        (-101.294, 3.62, None),  # 5
        (-14.523, 3.79, 1.8042),
        (-33.376, 0.2, None),
        (-1300.557, 2.75, 1.702),
        (-46.531, d9, None),
        (21.419, 6.18, 1.497),  # 10
        (-126.417, 0.2, None),
        (35.689, 4.05, 1.497),
        (-129.463, 2.16, None),
        (-50.18, 1.2, 1.7725),
        (37.226, 3.0, 1.5425),  # 15
        (-285.047, 4.42, None),
        (-150.203, 1.2, 1.8045),
        (24.526, 6.3, 1.48749),
        (-31.324, 0.23, None),
        (-224.703, 3.97, 1.497),  # 20
        (-30.731, d21, None),
        (-100.0, 3.0, 1.8061),
        (-44.0, 0.63, None),
        (INF, 3.0, 1.48745),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7545581B2/table-4")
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
