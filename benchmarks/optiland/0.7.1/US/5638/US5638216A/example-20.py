"""Zoom lens, 9 elements, 1 to 11.4 mm, f/1.8 to 2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d17, d19
    1: (0.16, 4.28, 1.44, 1.5, 0.237474),
    2: (2.68, 1.76, 0.68, 2.26, 0.234525),
    3: (4.16, 0.28, 1.44, 1.5, 0.246409),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (1.1367, -0.016291, -0.0011777, -0.0013402, 0.000334),
    17: (-2.9337, 0.00064953, -0.0041835, 0.00071471, -0.00058849),
}  # fmt: skip


def rows(d5, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (9.3789, 0.32, 1.80518),  # 1
        (4.7799, 1.42, 1.60311),
        (-1958.8153, 0.04, None),
        (4.4274, 0.76, 1.6935),
        (11.8724, d5, None),  # 5
        (5.2203, 0.1, 1.883),
        (1.3294, 0.6969, None),
        (-2.2055, 0.1, 1.6968),
        (2.4676, 0.22, None),
        (3.1846, 0.36, 1.84666),  # 10
        (-17.8021, d11, None),
        (INF, 0.22, None),
        (2.9619, 0.54, 1.58313),
        (-9.3072, d14, None),
        (3.4498, 0.1, 1.84666),  # 15
        (1.4681, 0.82, 1.58313),
        (-3.7291, d17, None),
        (INF, 1.06, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-20")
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
