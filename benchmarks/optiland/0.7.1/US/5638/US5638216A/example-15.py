"""Zoom lens, 9 elements, 1 to 11.4 mm, f/1.8 to 2.7. Optiland 0.7.1.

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
    1: (0.16, 3.68, 1.35, 1.85, 0.1574767),
    2: (2.32, 1.53, 0.46, 2.75, 0.1508272),
    3: (3.59, 0.26, 1.35, 1.85, 0.1446306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.2575, -0.027322, -0.0048957, -0.0047115, 0.00081345),
    18: (2.6314, 0.004412, -0.0038176, -0.012067, 0.0032148),
}  # fmt: skip


def rows(d5, d11, d14, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (8.044, 0.2222, 1.80518),  # 1
        (4.1639, 1.0185, 1.60311),
        (-119.295, 0.037, None),
        (3.6632, 0.5556, 1.6968),
        (8.7398, d5, None),  # 5
        (4.2892, 0.0926, 1.7725),
        (0.9801, 0.6119, None),
        (-1.7759, 0.0926, 1.6968),
        (4.7096, 0.2037, None),
        (3.3715, 0.2963, 1.84666),  # 10
        (-85.1174, d11, None),
        (INF, 0.2037, None),
        (2.676, 0.5556, 1.58313),
        (-10.0581, d14, None),
        (2.9875, 0.0926, 1.84666),  # 15
        (1.4119, 0.0696, None),
        (1.6419, 0.7222, 1.58313),
        (-3.442, d18, None),
        (INF, 0.9815, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-15")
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
