"""Zoom lens, 8 elements, 100 to 188.9 mm, f/4.1 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d16
    1: (50.27, 31.97, 49.17471),
    2: (26.33, 16.52, 88.587972),
    3: (2.21, 23.63, 105.617938),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 7.105e-08, 1.598e-11, -5.112e-16, -2.34e-20),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-1295.06, 4.72, 1.744),  # 1
        (50.4, 7.86, None),
        (58.45, 10.63, 1.72825),
        (149.56, d4, None),
        (54.94, 9.77, 1.51633),  # 5
        (-185.41, 0.42, None),
        (43.43, 13.55, 1.51633),
        (217.43, 1.93, None),
        (-159.29, 8.94, 1.80518),
        (38.19, 2.97, None),  # 10
        (115.08, 5.11, 1.72825),
        (-101.53, d12, None),
        (3490.42, 8.18, 1.6398),
        (-90.63, 4.76, None),
        (-65.39, 4.17, 1.60311),  # 15
        (257.28, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270866A/example-2")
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
