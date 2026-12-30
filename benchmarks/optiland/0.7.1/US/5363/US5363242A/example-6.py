"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.65. Optiland 0.7.1.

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
    1: (0.24, 2.49, 0.96, 1.111484),
    2: (2.54, 0.19, 1.02, 1.04957),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.08021, 0.01869, -0.02128),
    13: (0.0, -0.05746, 0.0, 0.0),
    17: (0.0, 0.006837, 0.01595, -0.04367),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (7.535, 0.1562, 1.80518),  # 1
        (3.144, 0.5833, 1.60311),
        (-60.504, 0.0417, None),
        (2.951, 0.4167, 1.7725),
        (8.713, d5, None),  # 5
        (4.607, 0.125, 1.883),
        (0.814, 0.4535, None),
        (-1.338, 0.125, 1.51742),
        (1.307, 0.2917, 1.84666),
        (-383.302, d10, None),  # 10
        (INF, 0.2188, None),
        (4.584, 0.5, 1.58313),
        (-4.266, d13, None),
        (2.647, 0.1458, 1.84666),
        (1.24, 0.0027, None),  # 15
        (1.261, 0.875, 1.58313),
        (-2.679, 0.8333, None),
        (INF, 0.8333, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5363242A/example-6")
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
