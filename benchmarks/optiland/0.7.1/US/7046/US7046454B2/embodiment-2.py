"""Zoom lens, 8 elements, 2.49 to 5.69 mm, f/0.95 to 1.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.12  # no value depends on it

POSITIONS = {  # d7, d8, d15, d17
    1: (9.93, 5.46, 2.0, 1.324012),
    2: (2.11, 0.85, 6.61, 1.30907),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (-1.4878057, -0.0009808512, 0.0003104345, -0.000394231, 2.909605e-05, 1.191683e-05, -3.296691e-06, -2.360361e-07, 5.284274e-08),
    15: (-3.4098731, -0.001634326, 0.001315548, -0.0005586721, 4.228572e-05, 3.792502e-06, 3.222287e-08, -1.321672e-07, -1.398418e-08),
}  # fmt: skip


def rows(d7, d8, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (27.798, 0.75, 1.755),  # 1
        (7.962, 0.5, None),
        (9.615, 0.8, 1.7552),
        (5.55, 3.557, None),
        (-10.5, 0.64, 1.497),  # 5
        (9.821, 2.58, 1.84666),
        (64.005, d7, None),
        (INF, d8, None),
        (11.047, 2.882, 1.6968),
        (74.985, 0.438, None),  # 10
        (7.821, 4.739, 1.497),
        (-19.779, 0.65, 1.84666),
        (8.808, 0.301, None),
        (7.124, 4.265, 1.6935),
        (-11.945, d15, None),  # 15
        (INF, 3.32, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7046454B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
