"""Zoom lens, 5 elements, 39.01 to 82.57 mm, f/4.4 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d9
    1: (8.58, 9.62, 15.12946),
    2: (7.24, 3.38, 38.26011),
    3: (6.22, 0.22, 62.92177),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.5413, -4.986e-06, 8.155e-07, 1.223e-08, 9.304e-11, 7.065e-14, -1.363e-14),
    2: (-0.2056, 2.179e-05, 9.499e-07, 8.386e-09, 1.231e-10, 4.337e-13, -1.015e-14),
    5: (-0.9713, -7.737e-06, -2.031e-07, -5.159e-10, 4.186e-12, 3.886e-14, -2.251e-15),
    8: (-0.7335, 1.409e-05, -6.753e-08, -2.022e-10, -4.991e-12, -1.114e-14, 6.112e-16),
}  # fmt: skip


def rows(d2, d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-17.45, 2.08, 1.5387),  # 1
        (-19.5, d2, None),
        (36.3, 1.5, 1.5949),
        (12.02, 6.3, 1.4938),
        (-15.06, d5, None),  # 5
        (-32.92, 2.5, 1.5949),
        (-18.64, 3.42, None),
        (-12.39, 2.0, 1.4938),
        (42.68, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315440A/example-6")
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
out["back_1"] = None  # this program cannot calculate it
out["back_2"] = None  # this program cannot calculate it
out["back_3"] = None  # this program cannot calculate it
print(json.dumps(out))
