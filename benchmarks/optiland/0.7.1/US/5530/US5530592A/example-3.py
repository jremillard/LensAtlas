"""Zoom lens, 12 elements, 1 to 10 mm, f/1.65 to 1.85. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d15, d25
    1: (0.28, 5.35, 2.46, 0.727946),
    2: (3.33, 2.3, 1.89, 1.298148),
    3: (5.36, 0.27, 2.46, 0.728401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (9.75, -0.0004632, 0.0006703, 7.613e-05, 6.047e-05),
}  # fmt: skip


def rows(d5, d11, d15, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (13.935, 0.321, 1.80518),  # 1
        (6.199, 1.16, 1.60311),
        (-46.242, 0.035, None),
        (6.062, 0.642, 1.6968),
        (18.709, d5, None),  # 5
        (5.215, 0.142, 1.883),
        (1.64, 0.653, None),
        (-2.61, 0.142, 1.6968),
        (2.588, 0.178, None),
        (3.06, 0.392, 1.84666),  # 10
        (-19.876, d11, None),
        (INF, 0.267, None),
        (8.618, 0.714, 1.60342),
        (-1.616, 0.142, 1.7725),
        (-19.46, d15, None),  # 15
        (-104.168, 0.446, 1.51633),
        (-4.034, 0.026, None),
        (8.573, 0.178, 1.84666),
        (2.919, 0.714, 1.48749),
        (-11.679, 0.026, None),  # 20
        (3.431, 0.5, 1.51633),
        (-22.41, 0.714, None),
        (INF, 0.446, 1.51633),
        (INF, 3.571, 1.60342),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530592A/example-3")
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
