"""Zoom lens, 14 elements, 1 to 10 mm, f/1.65 to 1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d16, d26
    1: (0.25, 5.35, 2.61, 0.8178939),
    2: (3.29, 2.3, 2.02, 1.410049),
    3: (5.33, 0.27, 2.61, 0.8183121),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (9.753, -2.024e-05, 0.001009, -2.656e-05, 3.29e-05),
}  # fmt: skip


def rows(d6, d12, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (12.257, 0.285, 1.80518),  # 1
        (5.953, 0.267, None),
        (7.776, 0.803, 1.497),
        (-246.325, 0.035, None),
        (5.666, 0.928, 1.6968),  # 5
        (226.941, d6, None),
        (5.144, 0.142, 1.883),
        (1.664, 0.667, None),
        (-2.6, 0.142, 1.6968),
        (2.617, 0.178, None),  # 10
        (3.115, 0.392, 1.84666),
        (-21.49, d12, None),
        (INF, 0.267, None),
        (8.69, 0.714, 1.61293),
        (-1.618, 0.142, 1.7725),  # 15
        (-17.47, d16, None),
        (-80.048, 0.446, 1.48749),
        (-4.119, 0.026, None),
        (8.509, 0.178, 1.84666),
        (2.945, 0.714, 1.48749),  # 20
        (-11.983, 0.026, None),
        (3.435, 0.5, 1.51633),
        (-25.034, 0.714, None),
        (INF, 0.446, 1.51633),
        (INF, 3.571, 1.60342),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530592A/example-6")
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
