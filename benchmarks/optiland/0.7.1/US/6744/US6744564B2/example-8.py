"""Zoom lens, 7 elements, 4.517 to 12.891 mm, f/2.73 to 4.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d13
    1: (14.10503, 2.53628, 0.92173),
    2: (3.87916, 6.24913, 2.00866),
    3: (1.5, 13.18371, 0.98271),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00074871, 1.6887e-05, -1.7692e-06),
    6: (0.0, -0.001176, 5.5788e-05, -2.4495e-05),
}  # fmt: skip


def rows(d4, d10, d13):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (68.183, 0.7, 1.7432),  # 1
        (5.2637, 2.0, None),
        (8.9627, 1.8, 1.84666),
        (15.6301, d4, None),
        (INF, 1.2, None),  # 5
        (3.2578, 2.0, 1.7432),
        (2.7435, 0.6, None),
        (8.2026, 2.0, 1.762),
        (-3.5116, 0.65, 1.84666),
        (-34.7761, d10, None),  # 10
        (16.7864, 0.65, 1.84666),
        (9.4111, 1.8, 1.801),
        (-70.135, d13, None),
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),  # 15
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2107, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6744564B2/example-8")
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
