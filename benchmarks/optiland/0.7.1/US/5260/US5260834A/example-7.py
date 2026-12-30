"""Zoom lens, 8 elements, 10.3 to 26.19 mm, f/2.06 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.52  # no value depends on it

POSITIONS = {  # d4, d9, d10, d16, d23
    1: (1.0, 6.38, 6.653, 6.822, 1.29686),
    2: (4.199, 3.18, 4.684, 8.792, 1.296659),
    3: (6.38, 1.0, 1.8, 11.675, 1.296849),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.00043326, -1.8092e-06, -7.5075e-08),
    16: (0.0, -0.00013721, 6.8246e-06, -6.0434e-07),
    17: (0.0, -0.00011475, 1.0479e-05, -3.9435e-07),
}  # fmt: skip


def rows(d4, d9, d10, d16, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (17.5774, 1.1, 1.84666),  # 1
        (12.1065, 0.37, None),
        (14.9556, 3.2, 1.6968),
        (-49.1453, d4, None),
        (-38.5589, 0.9, 1.801),  # 5
        (9.0436, 1.5, None),
        (-9.5917, 0.8, 1.58267),
        (10.9495, 2.0, 1.84666),
        (-34.9714, d9, None),
        (INF, d10, None),  # 10
        (7.7536, 5.0, 1.58913),
        (-18.4124, 0.15, None),
        (13.1789, 0.8, 1.84666),
        (6.2235, 1.7, None),
        (29.478, 2.9, 1.60311),  # 15
        (-25.6509, d16, None),
        (INF, 1.0, 1.49216),
        (INF, 0.7811, None),
        (INF, 1.6, 1.51633),
        (INF, 4.4, 1.54771),  # 20
        (INF, 0.5, None),
        (INF, 0.6, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260834A/example-7")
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
