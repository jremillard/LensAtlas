"""Zoom lens, 11 elements, 1 to 10 mm, f/1.65 to 1.85. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d15, d23
    1: (0.19, 5.35, 2.88, 0.539184),
    2: (3.24, 2.3, 2.36, 1.062066),
    3: (5.27, 0.27, 2.88, 0.547746),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (9.793, -0.003707, 0.003379, -0.001152, -0.0004489),
    20: (-0.143, 0.01004, 0.0009089, -0.0001559, -2.526e-05),
}  # fmt: skip


def rows(d5, d11, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (10.876, 0.321, 1.80518),  # 1
        (5.631, 1.16, 1.60311),
        (-32.694, 0.035, None),
        (6.601, 0.571, 1.6968),
        (15.12, d5, None),  # 5
        (6.05, 0.142, 1.883),
        (1.679, 0.703, None),
        (-2.707, 0.142, 1.6968),
        (2.918, 0.178, None),
        (3.235, 0.392, 1.84666),  # 10
        (-23.215, d11, None),
        (INF, 0.267, None),
        (112.15, 0.714, 1.60342),
        (-1.888, 0.142, 1.804),
        (-6.647, d15, None),  # 15
        (3.724, 0.642, 1.48749),
        (-7.678, 0.026, None),
        (5.683, 0.178, 1.84666),
        (2.652, 0.821, 1.48749),
        (-4.896, 0.714, None),  # 20
        (INF, 0.446, 1.51633),
        (INF, 3.571, 1.60342),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530592A/example-4")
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
