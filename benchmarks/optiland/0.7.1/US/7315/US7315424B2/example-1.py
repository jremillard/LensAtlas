"""Zoom lens, 10 elements, 5.95 to 45.93 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.436  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d17, d19, d21
    1: (0.4, 18.17, 7.02, 2.0, 0.992952),
    2: (9.14, 6.62, 8.5, 5.77, 0.986692),
    3: (16.02, 1.99, 19.45, 2.4, 0.985757),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-1.7174, 0.000164017, 8.0284e-07, 1.88795e-08),
    13: (-0.165387, 0.000179023, -1.56975e-06, 1.0472e-07),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (20.249, 1.0, 1.84666),  # 1
        (14.163, 0.3, None),
        (14.756, 3.6, 1.6968),
        (588.446, d4, None),
        (42.566, 0.65, 1.883),  # 5
        (6.411, 3.21, None),
        (-16.8, 0.6, 1.6968),
        (36.609, 0.6, None),
        (16.196, 1.8, 1.92286),
        (104.247, d10, None),  # 10
        (INF, 0.7, None),
        (8.853, 2.3, 1.58313),
        (-17.423, 0.2, None),
        (4.563, 1.9, 1.48749),
        (13.129, 0.5, 1.63555),  # 15
        (-106.19, 0.7, 1.80518),
        (3.601, d17, None),
        (8.977, 2.0, 1.48749),
        (116.182, d19, None),
        (INF, 1.3, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7315424B2/example-1")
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
