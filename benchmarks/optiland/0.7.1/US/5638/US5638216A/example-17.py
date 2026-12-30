"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.8 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d18, d20
    1: (0.13, 2.37, 1.15, 1.42, 0.1778034),
    2: (1.47, 1.03, 0.59, 1.98, 0.184299),
    3: (2.25, 0.25, 1.15, 1.42, 0.1784635),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (3.1043, -0.051272, -0.010953, -0.015897, 0.0031265),
    18: (-0.094375, -0.0048662, -0.012034, -0.027018, -0.0012075),
}  # fmt: skip


def rows(d5, d11, d14, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (6.324, 0.1947, 1.80518),  # 1
        (3.165, 0.9027, 1.60311),
        (-87.4342, 0.0354, None),
        (2.8222, 0.5133, 1.6968),
        (8.483, d5, None),  # 5
        (4.9314, 0.0885, 1.7725),
        (0.9856, 0.4729, None),
        (-1.6895, 0.0885, 1.6968),
        (1.6999, 0.1593, None),
        (2.1174, 0.2655, 1.84666),  # 10
        (20.3479, d11, None),
        (INF, 0.1947, None),
        (2.4625, 0.5133, 1.58313),
        (-5.2581, d14, None),
        (2.597, 0.0885, 1.84666),  # 15
        (1.2012, 0.0524, None),
        (1.3721, 0.6903, 1.58313),
        (-2.552, d18, None),
        (INF, 0.9381, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-17")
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
