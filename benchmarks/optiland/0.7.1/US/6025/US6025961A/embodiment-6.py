"""Zoom lens, 5 elements, 7.2 to 20.9 mm, f/3.43 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (17.682, 3.0, 4.854936),
    2: (8.748, 7.597, 4.857802),
    3: (3.5, 15.42, 4.849219),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00011342, 9.5012e-07, 3.0259e-08, -7.7644e-10, 7.5944e-12),
    8: (0.0, -0.001152, -2.779e-05, -3.8221e-07, -7.5295e-10, -5.2428e-13),
    9: (0.0, 0.00029172, 3.9502e-05, 3.0055e-07, 5.1411e-10, 9.8641e-13),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (36.213, 1.562, 1.805),  # 1
        (5.697, 2.25, None),
        (7.603, 2.623, 1.80518),
        (10.754, d4, None),
        (INF, 1.5, None),  # 5
        (4.881, 4.287, 1.48749),
        (-44.215, 0.51, None),
        (-30.927, 2.124, 1.84666),
        (58.669, 1.158, None),
        (42.029, 2.254, 1.51823),  # 10
        (48.047, d11, None),
        (INF, 4.0, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-6")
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
