"""Zoom projection lens, 10 elements, 16.72 to 21.42 mm, f/1.95 to 2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.84  # no value depends on it

POSITIONS = {  # d4, d6, d9, d17, d22
    1: (19.72, 44.21, 10.61, 0.6, 12.8272),
    2: (17.22, 27.03, 16.59, 14.29, 12.83669),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.117e-05, -1.127e-07, 3.619e-10, -6.12e-13, 4.159e-16),
    2: (0.0, 1.982e-05, -1.527e-07, 3.935e-10, -3.409e-13, -7.9e-16),
}  # fmt: skip


def rows(d4, d6, d9, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (75.11, 3.0, 1.58313),  # 1
        (20.35, 11.79, None),
        (-45.67, 1.5, 1.48749),
        (50.11, d4, None),
        (-242.74, 4.72, 1.8061),  # 5
        (-50.01, d6, None),
        (40.66, 4.34, 1.60738),
        (-311.47, 15.76, None),
        (INF, d9, None),
        (-196.78, 1.0, 1.834),  # 10
        (21.89, 4.94, 1.48749),
        (-27.53, 2.64, None),
        (-16.65, 1.2, 1.834),
        (49.19, 5.2, 1.48749),
        (-25.49, 2.19, None),  # 15
        (266.17, 7.69, 1.48749),
        (-22.85, d17, None),
        (66.65, 3.49, 1.7495),
        (-162.33, 2.0, None),
        (INF, 23.61, 1.51633),  # 20
        (INF, 18.0, 1.80518),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7433130B2/embodiment-6")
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
