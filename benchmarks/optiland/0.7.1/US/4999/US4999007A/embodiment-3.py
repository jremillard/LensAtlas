"""Zoom lens, 6 elements, 6.5 to 13 mm, f/2.8 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d5, d13
    1: (32.171, 4.12, 13.62142),
    2: (18.876, 3.16, 14.58132),
    3: (5.0, 1.0, 16.74097),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -6.2284e-05, 4.4367e-07, -1.0183e-08),
}  # fmt: skip


def rows(d4, d5, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (29.0559, 2.1752, 1.6779),  # 1
        (12.5083, 6.0503, None),
        (11.7655, 2.279, 1.69895),
        (10.3647, d4, None),
        (INF, d5, None),  # 5
        (9.3732, 1.9346, 1.697),
        (536.7007, 2.1171, None),
        (-8.4278, 1.763, 1.69895),
        (12.9798, 0.7974, None),
        (84.0854, 1.5599, 1.6779),  # 10
        (-12.061, 0.2482, None),
        (65.4025, 1.5787, 1.6779),
        (-11.8216, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4999007A/embodiment-3")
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
