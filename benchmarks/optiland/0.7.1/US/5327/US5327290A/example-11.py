"""Zoom lens, 3 elements, 39.3 to 77.5 mm, f/4 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (22.768, 11.73171),
    2: (16.425, 28.96665),
    3: (11.908, 53.1567),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.5018, -3.2667e-05, -1.9314e-07, -2.6162e-08, 7.5722e-10, -1.3941e-11),
    2: (-1.94829, 2.8608e-05, 1.8842e-07, -2.4996e-09, 4.938e-11, -6.727e-12),
    4: (0.002, 4.109e-05, 3.7818e-08, 5.8283e-10, 3.6793e-11, -3.458e-13),
    5: (1.7377, 4.8509e-05, -2.3791e-07, 2.1497e-09, -4.2474e-11, 1.7971e-13),
    6: (-3.1359, 2.9356e-05, 2.9483e-08, -2.543e-09, 7.9055e-12, 4.0582e-15),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (-36.716, 1.222, 1.8335),  # 1
        (-64.476, 7.065, None),
        (-188.456, 4.548, 1.5168),
        (-12.087, d4, None),
        (-50.454, 1.0, 1.7725),  # 5
        (45.05, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-11")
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
