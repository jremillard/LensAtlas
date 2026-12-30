"""Zoom lens, 10 elements, 1 to 10.12 mm, f/1.85 to 2.25. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d15, d22
    1: (0.17, 3.31, 1.23, 1.017227),
    2: (2.6, 0.47, 0.5, 2.163065),
    3: (3.65, 0.2, 1.07, 0.804607),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.123, 9.955e-05, -4.822e-06, -5.351e-07, 1.27e-07),
    14: (0.0, -0.02005, -0.0005591, -0.0001411, -2.101e-05),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (14.207, 0.251, 1.84666),  # 1
        (5.424, 0.188, None),
        (6.575, 0.816, 1.6968),
        (-37.145, 0.041, None),
        (3.934, 0.816, 1.6968),  # 5
        (16.731, d6, None),
        (13.143, 0.167, 1.7725),
        (1.136, 0.565, None),
        (-2.681, 0.146, 1.72),
        (2.294, 0.209, None),  # 10
        (2.751, 0.46, 1.84666),
        (-36.774, d12, None),
        (INF, 0.313, None),
        (12.062, 0.627, 1.58313),
        (-2.907, d15, None),  # 15
        (9.259, 0.167, 1.84666),
        (2.282, 0.711, 1.51633),
        (-3.868, 0.209, None),
        (-22.883, 0.502, 1.48749),
        (-2.818, 1.046, None),  # 20
        (INF, 1.046, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754346A/example-20")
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
