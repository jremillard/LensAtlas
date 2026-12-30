"""Zoom lens, 7 elements, 1 to 2.49 mm, f/2.53 to 4.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (3.02, 0.92, 0.245518),
    2: (1.12, 2.53, 0.138011),
    3: (0.69, 3.38, 0.084298),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.0438413, 0.00571643, -0.0322625, 0.0191194, -0.00699028),
    13: (0.0, 0.0353749, 0.0152097, -0.0284025, -0.0344719, -0.000929317),
    14: (0.0, -0.0058007, -0.00476824, 0.0113959, -0.00715811, 0.0),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (4.9611, 0.2729, 1.6779),  # 1
        (1.4241, 0.4217, None),
        (5.5014, 0.1488, 1.7725),
        (1.4666, 0.3324, None),
        (1.9844, 0.4465, 1.84666),  # 5
        (4.9611, d6, None),
        (INF, 0.0992, None),
        (1.227, 0.4217, 1.834),
        (7.9693, 0.058, None),
        (-4.8969, 0.3969, 1.80518),  # 10
        (1.0982, 0.0509, None),
        (1.6085, 0.3721, 1.6935),
        (-2.9553, d13, None),
        (3.0851, 0.3721, 1.58313),
        (-24.8055, 0.4961, None),  # 15
        (INF, 0.8682, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6308011B1/example-10")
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
