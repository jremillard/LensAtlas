"""Zoom lens for a video camera, 8 elements, 7.5 to 20.25 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (0.763, 0.765, 9.663, 1.0003),
    2: (5.685, 1.231, 4.275, 1.0006),
    3: (9.592, 0.686, 0.913, 1.0005),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.00054755, 3.5175e-05, -7.512e-06),
    17: (0.0, 0.0007151, 2.7054e-06, 1.0865e-06),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (16.1628, 0.8746, 1.84666),  # 1
        (11.7181, 0.2, None),
        (12.1744, 3.7183, 1.6968),
        (312.3193, d4, None),
        (217.2879, 0.7, 1.6968),  # 5
        (7.8358, 1.2561, None),
        (-28.9059, 0.9997, 1.617),
        (10.206, d8, None),
        (11.2461, 1.9897, 1.84666),
        (43.9245, d10, None),  # 10
        (INF, 0.8003, None),
        (36.2985, 2.499, 1.72),
        (-10.5487, 0.8211, None),
        (-4.2523, 0.8653, 1.80518),
        (-19.4341, 0.05, None),  # 15
        (43.8965, 3.2996, 1.6935),
        (-5.5041, 10.41, None),
        (INF, 1.2, 1.51633),
        (INF, 3.3, 1.54771),
        (INF, 0.375, None),  # 20
        (INF, 0.45, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315438A/example-3")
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
