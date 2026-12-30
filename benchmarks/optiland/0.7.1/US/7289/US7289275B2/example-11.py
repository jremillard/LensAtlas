"""Zoom lens, 7 elements, 4.5 to 24.35 mm, f/2.74 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (23.38, 3.95, 4.25, 0.502698),
    2: (5.25, 16.12, 3.96, 0.498051),
    3: (1.8, 28.69, 3.25, 0.505716),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.31424, 0.000616883, 3.1684e-06, 1.01182e-08, -3.58477e-10),
    8: (-2.76663, 0.00125488, -1.10959e-05, 3.02464e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (28.104, 1.8, 1.882997),  # 1
        (5.326, 2.67, None),
        (9.52, 1.75, 1.92286),
        (16.301, d4, None),
        (INF, 0.2, None),  # 5
        (10.497, 1.5, 1.620411),
        (91.154, 0.1, None),
        (6.413, 2.05, 1.788001),
        (-27.354, 1.5, 2.0033),
        (5.137, 0.5, None),  # 10
        (24.649, 1.2, 1.834),
        (-22.165, d12, None),
        (15.118, 1.6, 1.51633),
        (-112.01, d14, None),
        (INF, 1.0, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289275B2/example-11")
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
