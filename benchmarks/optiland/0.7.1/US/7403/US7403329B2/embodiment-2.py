"""Zoom lens, 6 elements, 4.507 to 12.894 mm, f/2.64 to 4.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d12, d18
    1: (13.30618, 1.5, 4.74901, 1.27824),
    2: (4.75184, 3.08274, 9.41971, 1.26808),
    3: (1.5, 2.7, 14.70741, 1.27439),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0010701, 5.8959e-06, -2.3038e-06),
    7: (0.0, -0.0010831, -2.1195e-05, -2.0599e-06),
    13: (0.0, 6.5428e-07, -4.8351e-05, 2.5499e-06),
}  # fmt: skip


def rows(d4, d10, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-150.131, 0.7, 1.7432),  # 1
        (4.9004, 2.4176, None),
        (10.7774, 2.0, 1.84666),
        (26.6528, d4, None),
        (INF, 0.8, None),  # 5
        (INF, -0.1, None),
        (4.672, 2.2, 1.7432),
        (-31.5317, 0.2, None),
        (11.5148, 0.7, 1.84666),
        (3.5872, d10, None),  # 10
        (12.2101, 1.2, 1.6968),
        (60.4963, d12, None),
        (14.2283, 1.3, 1.7432),
        (INF, 0.6, 1.7432),
        (INF, 0.1, 1.51633),  # 15
        (INF, 1.3, None),
        (INF, 0.75, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7403329B2/embodiment-2")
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
