"""Zoom lens, 10 elements, 5.944 to 16.941 mm, f/2.681 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d15, d18, d22
    1: (14.572, 2.685, 2.893, 0.819789),
    2: (8.372, 1.388, 10.39, 0.768923),
    3: (2.082, 4.657, 13.411, 0.749048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 0.0, 0.0, 0.0, -1.68206e-09, -1.56722e-10),
    14: (0.0, 0.000913893, 3.1159e-05, 3.6187e-06, -2.64497e-07, 0.0),
    15: (0.0, 0.00209991, 4.51156e-05, 7.89522e-06, -4.36341e-07, 0.0),
    19: (0.0, -0.000733219, 2.72532e-05, 0.0, 0.0, 0.0),
    20: (0.0, -9.57789e-05, 2.61156e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.7, 1.7725),  # 1
        (5.998, 2.325, None),
        (INF, 7.16, 1.84666),
        (INF, 0.1, None),
        (187.663, 0.6, 1.48749),  # 5
        (11.323, 1.457, 1.8061),
        (100.449, d7, None),
        (INF, 0.1, None),
        (10.946, 1.68, 1.67003),
        (-67.617, 0.1, None),  # 10
        (7.828, 3.344, 1.497),
        (-28.442, 0.786, 1.84666),
        (11.474, 1.536, None),
        (27.094, 1.2, 1.53048),
        (294.585, d15, None),  # 15
        (34.36, 0.703, 1.883),
        (5.622, 1.964, 1.71736),
        (17.636, d18, None),
        (48.043, 2.522, 1.53048),
        (-8.704, 1.166, None),  # 20
        (INF, 1.1, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7379250B2/example-1")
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
