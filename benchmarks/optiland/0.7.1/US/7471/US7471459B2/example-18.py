"""Zoom lens, 6 elements, 6.57 to 18.98 mm, f/3.45 to 5.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (12.0, 3.43, 6.14),
    2: (3.86, 3.42, 10.68),
    3: (0.75, 3.98, 15.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.149, 0.00124435, -1.98574e-05, 3.59908e-06, -1.88547e-07, 4.156e-09),
    6: (-0.865, 0.00108744, 4.80167e-06, 4.78886e-06, -2.7171e-07, 0.0),
    9: (-0.991, 0.00435654, 0.000114301, 0.000101025, -5.58436e-06, 0.0),
    10: (0.0, -0.000255757, 1.69488e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (24.92, 0.5, 1.80495),  # 1
        (4.37, 1.57, None),
        (6.67, 1.62, 2.00069),
        (10.33, d4, None),
        (INF, -0.35, None),  # 5
        (4.62, 2.21, 1.8061),
        (50.0, 0.54, 1.84666),
        (4.6, 1.69, 1.51553),
        (11.68, d9, None),
        (11.34, 1.0, 1.53113),  # 10
        (74.73, d11, None),
        (INF, 0.5, 1.51633),
        (INF, 0.4, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471459B2/example-18")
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
