"""Zoom lens, 13 elements, 17.51 to 38.5 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.88  # no value depends on it

POSITIONS = {  # d2, d6, d12, d18, d24
    1: (13.74, 24.65, 1.01, 10.95, 39.72841),
    2: (13.74, 11.15, 6.28, 5.68, 49.3021),
    3: (13.74, 5.55, 10.73, 1.22, 58.86589),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.541946e-05, -1.703973e-08, 1.550544e-11, -3.917946e-15),
    4: (0.0, 1.588787e-05, -1.398091e-08, 7.979067e-11, 0.0),
    21: (0.0, 8.893654e-06, 4.019287e-08, -2.818461e-10, 7.97137e-13),
}  # fmt: skip


def rows(d2, d6, d12, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (1381.812, 3.5, 1.58313),  # 1
        (20.079, d2, None),
        (-119.765, 1.3, 1.7725),
        (26.434, 1.32, None),
        (23.868, 4.35, 1.84666),  # 5
        (50.526, d6, None),
        (INF, 0.5, None),
        (36.74, 1.2, 1.84666),
        (20.162, 4.99, 1.51633),
        (-54.769, 0.15, None),  # 10
        (33.954, 3.19, 1.6779),
        (-122.644, d12, None),
        (INF, 1.5, None),
        (-50.807, 1.0, 1.863),
        (51.18, 0.67, None),  # 15
        (161.213, 1.0, 1.72342),
        (17.174, 3.49, 1.80518),
        (-4559.135, d18, None),
        (55.808, 5.68, 1.48749),
        (-25.763, 0.5, 1.57159),  # 20
        (-30.372, 0.15, None),
        (134.832, 1.2, 1.834),
        (18.611, 6.95, 1.48749),
        (-56.393, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7151636B2/embodiment-3")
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
