"""Zoom lens, 10 elements, 1 to 10.06 mm, f/1.85 to 2.24. Optiland 0.7.1.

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
    1: (0.17, 3.32, 1.23, 1.018715),
    2: (2.61, 0.48, 0.49, 2.160338),
    3: (3.65, 0.2, 1.06, 0.8429133),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.07283, -0.01913, -0.001473, -1.149e-06, 3.072e-06),
    14: (8.4e-09, -0.01997, -0.0005556, -0.0001398, -2.077e-05),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (13.619, 0.251, 1.84666),  # 1
        (5.474, 0.188, None),
        (6.931, 0.817, 1.6968),
        (-36.423, 0.041, None),
        (3.968, 0.817, 1.6968),  # 5
        (17.959, d6, None),
        (13.159, 0.167, 1.7725),
        (1.137, 0.565, None),
        (-2.685, 0.146, 1.72),
        (2.296, 0.209, None),  # 10
        (2.754, 0.461, 1.84666),
        (-36.821, d12, None),
        (INF, 0.314, None),
        (12.078, 0.628, 1.58313),
        (-2.911, d15, None),  # 15
        (9.271, 0.167, 1.84666),
        (2.285, 0.712, 1.51633),
        (-3.873, 0.209, None),
        (-22.913, 0.502, 1.48749),
        (-2.822, 1.047, None),  # 20
        (INF, 1.047, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-18")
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
