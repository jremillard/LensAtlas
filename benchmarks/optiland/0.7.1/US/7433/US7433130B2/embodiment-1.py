"""Zoom projection lens, 10 elements, 15.05 to 22.28 mm, f/1.95 to 2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.75  # no value depends on it

POSITIONS = {  # d4, d6, d9, d12, d17, d22
    1: (28.08, 49.55, 12.13, 2.73, 3.06, 12.85739),
    2: (19.03, 28.47, 23.55, 5.85, 18.64, 12.85747),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.403e-05, -1.119e-07, 3.418e-10, -5.654e-13, 3.833e-16),
    2: (0.0, 1.995e-05, -1.267e-07, 1.463e-10, 5.385e-13, -2.316e-15),
}  # fmt: skip


def rows(d4, d6, d9, d12, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (80.64, 3.0, 1.58313),  # 1
        (19.13, 11.32, None),
        (-58.24, 1.5, 1.48749),
        (39.97, d4, None),
        (161.59, 4.24, 1.834),  # 5
        (-89.08, d6, None),
        (39.24, 3.41, 1.57099),
        (-1224.13, 3.65, None),
        (INF, d9, None),
        (222.14, 1.0, 1.834),  # 10
        (18.81, 5.64, 1.48749),
        (-35.48, d12, None),
        (-18.89, 1.2, 1.834),
        (56.11, 5.11, 1.48749),
        (-27.83, 0.15, None),  # 15
        (104.58, 6.79, 1.48749),
        (-24.37, d17, None),
        (366.06, 2.69, 1.78472),
        (-75.93, 2.0, None),
        (INF, 23.61, 1.51633),  # 20
        (INF, 18.0, 1.80518),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7433130B2/embodiment-1")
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
print(json.dumps(out))
