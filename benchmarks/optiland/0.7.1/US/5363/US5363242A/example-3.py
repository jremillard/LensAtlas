"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.65. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d20
    1: (0.11, 2.4, 1.114715),
    2: (2.32, 0.2, 1.105724),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 0.04278, 0.0, 0.0),
    13: (0.0, -0.02381, 0.01087, -0.01194),
    18: (0.0, -0.0007678, 0.0016, -0.02103),
}  # fmt: skip


def rows(d5, d11, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (6.585, 0.1562, 1.80518),  # 1
        (2.975, 0.5833, 1.60311),
        (-311.492, 0.0417, None),
        (2.815, 0.4167, 1.7725),
        (7.929, d5, None),  # 5
        (2.843, 0.125, 1.883),
        (0.912, 0.4739, None),
        (-1.275, 0.125, 1.56873),
        (1.325, 0.0949, None),
        (1.683, 0.2917, 1.84666),  # 10
        (22.414, d11, None),
        (INF, 0.2188, None),
        (3.761, 0.5, 1.58313),
        (-4.456, 1.0, None),
        (2.886, 0.1458, 1.84666),  # 15
        (1.292, 0.0098, None),
        (1.34, 0.875, 1.58313),
        (-2.537, 0.8333, None),
        (INF, 0.8333, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5363242A/example-3")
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
