"""Zoom lens for a video camera, 8 elements, 7 to 21 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (0.763, 0.8, 11.311, 0.9997),
    2: (6.41, 1.474, 4.989, 1.0003),
    3: (10.996, 0.8, 1.078, 0.999),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 0.0001531, -8.7951e-06, 4.1752e-06),
    17: (0.0, 0.00055985, 4.3635e-06, 1.5596e-06),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (16.598, 0.9, 1.84666),  # 1
        (12.7272, 0.4191, None),
        (13.9951, 3.7648, 1.6968),
        (946.1306, d4, None),
        (-358.8426, 0.7, 1.6968),  # 5
        (7.0228, 1.4316, None),
        (-62.6283, 0.7, 1.617),
        (12.1491, d8, None),
        (10.5796, 1.6, 1.84666),
        (29.7319, d10, None),  # 10
        (INF, 0.8, None),
        (36.1951, 2.3, 1.72),
        (-9.1639, 0.7, None),
        (-4.0, 0.8, 1.80518),
        (-11.5, 0.03, None),  # 15
        (-22.2545, 2.7456, 1.6935),
        (-4.8895, 10.41, None),
        (INF, 1.2, 1.51633),
        (INF, 3.3, 1.54771),
        (INF, 0.375, None),  # 20
        (INF, 0.45, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315438A/example-6")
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
