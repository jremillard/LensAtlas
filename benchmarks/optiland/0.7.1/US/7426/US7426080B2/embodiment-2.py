"""Zoom projection lens, 12 elements, 16.72 to 27.75 mm, f/1.85 to 2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.84  # no value depends on it

POSITIONS = {  # d8, d11, d13, d16, d21, d26
    1: (22.92, 16.84, 11.0, 2.41, 0.6, 13.52916),
    2: (0.7, 0.15, 22.6, 8.34, 21.97, 13.51032),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 3.627e-06, -9.429e-09, 2.756e-10, -8.304e-13, 1.651e-15),
    4: (-4.329, 2.856e-05, -1.581e-07, 6.595e-10, -1.29e-12, 6.999e-16),
}  # fmt: skip


def rows(d8, d11, d13, d16, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (33.78, 2.0, 1.76182),  # 1
        (19.58, 6.48, None),
        (50.0, 3.5, 1.52996),
        (22.22, 13.88, None),
        (-18.9, 1.6, 1.48749),  # 5
        (133.27, 3.18, None),
        (-328.03, 4.98, 1.7495),
        (-33.53, d8, None),
        (79.15, 2.72, 1.8061),
        (-731.69, 26.8, None),  # 10
        (INF, d11, None),
        (33.21, 3.28, 1.51823),
        (139.01, d13, None),
        (84.81, 1.0, 1.834),
        (19.47, 5.59, 1.48749),  # 15
        (-58.04, d16, None),
        (-24.37, 1.1, 1.834),
        (41.8, 5.08, 1.48749),
        (-36.45, 0.15, None),
        (68.16, 7.36, 1.48749),  # 20
        (-28.08, d21, None),
        (144.44, 2.54, 1.80518),
        (-155.62, 2.0, None),
        (INF, 23.61, 1.51633),
        (INF, 18.0, 1.80518),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7426080B2/embodiment-2")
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
