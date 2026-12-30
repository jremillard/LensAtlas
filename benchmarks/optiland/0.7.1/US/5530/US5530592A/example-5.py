"""Zoom lens, 11 elements, 1 to 10 mm, f/1.65 to 1.8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d15, d24
    1: (0.19, 5.35, 2.25, 0.25847),
    2: (3.24, 2.3, 1.75, 0.757066),
    3: (5.27, 0.27, 2.25, 0.266902),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-4352.0, -0.00504, 0.00188, -0.001175, -0.0002798),
    21: (-5.51, 0.003988, 0.0005564, 0.0006141, -0.0002209),
}  # fmt: skip


def rows(d5, d11, d15, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (9.706, 0.321, 1.80518),  # 1
        (5.409, 1.16, 1.51633),
        (1713.793, 0.035, None),
        (6.342, 0.625, 1.6968),
        (31.759, d5, None),  # 5
        (4.624, 0.142, 1.883),
        (1.649, 0.722, None),
        (-2.569, 0.142, 1.6968),
        (2.896, 0.178, None),
        (3.254, 0.392, 1.84666),  # 10
        (-34.333, d11, None),
        (INF, 0.267, None),
        (121.593, 0.714, 1.61293),
        (-1.968, 0.142, 1.7725),
        (-6.912, d15, None),  # 15
        (3.821, 0.642, 1.51633),
        (-5.79, 0.026, None),
        (5.124, 0.178, 1.84666),
        (2.187, 0.535, None),
        (2.335, 0.821, 1.48749),  # 20
        (-4.801, 0.714, None),
        (INF, 0.446, 1.51633),
        (INF, 3.571, 1.60342),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530592A/example-5")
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
