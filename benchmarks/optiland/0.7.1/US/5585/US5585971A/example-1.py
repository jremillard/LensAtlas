"""Zoom lens, 6 elements, 36.2 to 67.99 mm, f/3.9 to 7.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (10.31, 10.008086),
    2: (5.78, 21.328481),
    3: (1.3, 42.350345),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.000135588, 1.15092e-06, 0.0, 0.0),
    10: (0.0, -4.67616e-05, -1.01744e-07, -4.93564e-09, 7.00164e-12),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (10.57, 1.8, 1.51633),  # 1
        (12.445, 1.25, None),
        (-71.488, 1.3, 1.64769),
        (127.939, 2.19, None),
        (INF, 2.0, None),  # 5
        (62.401, 1.0, 1.84666),
        (34.534, 3.13, 1.51633),
        (-12.82, d8, None),
        (-33.619, 2.43, 1.64769),
        (-21.778, 4.84, None),  # 10
        (-10.476, 1.2, 1.60311),
        (-84.247, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5585971A/example-1")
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
