"""Zoom lens, 8 elements, 100 to 197.96 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (130.15, 148.590914),
    2: (84.12, 165.302282),
    3: (5.91, 221.516219),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -7.7969e-08, -1.576e-11, 1.251e-15, -4.8487e-19),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (489.73, 11.42, 1.49171),  # 1
        (90.63, 24.62, None),
        (325.59, 11.42, 1.6223),
        (86.25, 23.05, None),
        (108.55, 16.2, 1.69895),  # 5
        (249.67, d6, None),
        (198.49, 12.74, 1.60311),
        (-996.01, 0.61, None),
        (87.16, 11.38, 1.51633),
        (299.22, 11.84, None),  # 10
        (93.11, 11.27, 1.51633),
        (379.29, 3.48, None),
        (-285.28, 16.58, 1.80518),
        (74.83, 5.24, None),
        (658.02, 15.5, 1.6668),  # 15
        (-98.59, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4400064A/example-2")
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
