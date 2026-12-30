"""Zoom lens, 10 elements, 1 to 7.6 mm, f/1.85 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.17, 2.54, 1.02, 1.135418),
    2: (2.52, 0.2, 1.02, 1.128666),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 0.0267, -0.008672, 0.01151),
    17: (0.0, 0.002614, 0.005568, -0.02832),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (6.471, 0.1562, 1.80518),  # 1
        (2.939, 0.5521, 1.60311),
        (87.958, 0.0417, None),
        (3.069, 0.3958, 1.7725),
        (10.666, d5, None),  # 5
        (5.513, 0.125, 1.883),
        (0.838, 0.4343, None),
        (-1.368, 0.125, 1.51742),
        (1.329, 0.2708, 1.84666),
        (-131.124, d10, None),  # 10
        (INF, 0.2188, None),
        (2.605, 0.5, 1.58313),
        (-14.156, d13, None),
        (2.831, 0.1458, 1.84666),
        (1.258, 0.0131, None),  # 15
        (1.311, 0.875, 1.58313),
        (-2.359, 0.8333, None),
        (INF, 0.8333, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5363242A/example-4")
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
print(json.dumps(out))
