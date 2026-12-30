"""Zoom lens, 5 elements, 36.19 to 102 mm, f/4.6 to 8.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7, d11
    1: (10.93, 1.5, 17.1, 7.110105),
    2: (10.64, 1.79, 6.52, 34.03051),
    3: (9.92, 2.51, 0.82, 70.09086),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.611e-05, -1.98299e-07, -1.29356e-09, 0.0),
    5: (0.0, 3.30453e-05, 5.69713e-08, 0.0, 0.0),
    9: (0.0, -2.66865e-05, 1.00677e-07, -1.15295e-09, 4.13689e-12),
}  # fmt: skip


def rows(d2, d5, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (24.178, 1.5, 1.7725),  # 1
        (17.28, d2, None),
        (INF, 1.0, None),
        (62.072, 5.0, 1.497),
        (-14.223, d5, None),  # 5
        (-26.049, 1.5, 1.80518),
        (-28.375, d7, None),
        (-112.885, 4.0, 1.54814),
        (-29.063, 4.64, None),
        (-17.13, 1.7, 1.7725),  # 10
        (123.475, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5365376A/example-8")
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
