"""Zoom lens, 11 elements, 1 to 10 mm, f/1.84 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20
    1: (0.17, 2.38, 1.49, 0.7980052),
    2: (1.95, 0.6, 0.55, 1.749871),
    3: (2.46, 0.1, 1.49, 0.8060619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.563, 0.01324, -0.001173, 0.01018, -0.003512),
    12: (-8.513, -0.00143, 0.009331, 0.0, 0.0),
    16: (0.03755, -0.01285, 0.007704, -0.005117, -0.005486),
}  # fmt: skip


def rows(d5, d10, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (11.777, 0.17, 1.92286),  # 1
        (4.095, 1.1, 1.78589),
        (-18.171, 0.04, None),
        (2.902, 0.55, 1.77248),
        (5.902, d5, None),  # 5
        (5.507, 0.12, 1.88299),
        (0.928, 0.48, None),
        (-1.147, 0.12, 1.66671),
        (1.478, 0.42, 1.84665),
        (-10.23, d10, None),  # 10
        (1.414, 0.61, 1.58312),
        (-4.268, 0.17, None),
        (INF, 0.19, None),
        (1.643, 0.12, 1.92286),
        (1.107, d15, None),  # 15
        (1.953, 0.54, 1.58312),
        (-1.737, 0.12, 1.84665),
        (-3.539, 0.18, None),
        (INF, 0.8, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5933283A/example-5")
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
