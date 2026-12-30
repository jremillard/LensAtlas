"""Zoom lens, 12 elements, 1 to 7.51 mm, f/1.6 to 2.2. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d18, d26
    1: (0.1, 2.6, 0.67, 0.459357),
    2: (0.81, 1.9, 0.45, 0.6735303),
    3: (2.46, 0.25, 1.01, 0.09858564),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.0325762, -0.010498, 0.0028759),
}  # fmt: skip


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (8.8399, 0.175, 1.80518),  # 1
        (3.4208, 0.6625, 1.62299),
        (-22.2667, 0.025, None),
        (2.7878, 0.4875, 1.6968),
        (7.4166, d5, None),  # 5
        (11.6424, 0.125, 1.7725),
        (1.0546, 0.36, None),
        (-3.2669, 0.1, 1.6968),
        (1.4918, 0.125, None),
        (1.7228, 0.3125, 1.84666),  # 10
        (9.0137, d11, None),
        (INF, 0.1875, None),
        (1.9953, 0.6625, 1.58313),
        (-2.3549, 0.025, None),
        (-16.7755, 0.2875, 1.60311),  # 15
        (-5.2583, 0.072, None),
        (-2.5776, 0.1125, 1.69895),
        (10.749, d18, None),
        (2.9101, 0.3546, 1.48749),
        (-17.6118, 0.0188, None),  # 20
        (1.8604, 0.125, 1.84666),
        (1.21, 0.0615, None),
        (1.6192, 0.3255, 1.60311),
        (INF, 0.75, None),
        (INF, 0.7462, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-8")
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
