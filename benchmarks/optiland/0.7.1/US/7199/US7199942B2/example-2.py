"""Zoom lens, 11 elements, 6.28 to 61.57 mm, f/1.85 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d11, d17, d20, d22
    1: (0.7, 19.34, 6.72, 4.34, 0.996513),
    2: (12.54, 7.5, 3.17, 7.89, 0.998285),
    3: (19.2, 0.84, 9.48, 1.58, 1.013462),
}

ASPHERES = {  # surface: K, A4, A6
    12: (-0.500073, -6.09516e-05, -2.37695e-07),
    17: (5436.3, 0.000233393, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (39.498, 1.2, 2.0033),  # 1
        (22.737, 4.78, 1.5924),
        (-687.265, 0.2, None),
        (20.473, 3.33, 1.5924),
        (87.94, d5, None),  # 5
        (66.529, 0.7, 1.696797),
        (5.916, 2.95, None),
        (-14.937, 0.6, 1.48749),
        (14.803, 0.57, None),
        (10.951, 1.15, 1.92286),  # 10
        (20.569, d11, None),
        (9.943, 3.05, 1.6935),
        (-41.794, 2.0, None),
        (INF, 1.6, None),
        (80.742, 0.6, 1.805181),  # 15
        (6.725, 2.53, 1.48749),
        (293.66, d17, None),
        (12.639, 2.3, 1.804),
        (-23.953, 0.6, 1.834),
        (603.052, d20, None),  # 20
        (INF, 2.21, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7199942B2/example-2")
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
