"""Zoom lens for reflex cameras, 10 elements, 29.5 to 76.08 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d20, d21
    1: (37.7, 2.34, 15.0, 0.0, 42.91628),
    2: (11.3, 8.93, 8.42, 10.49, 42.89432),
    3: (0.86, 15.51, 1.84, 20.98, 42.88444),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 7.335475e-06, -2.472863e-08, 4.115772e-10, -1.490244e-12),
}  # fmt: skip


def rows(d6, d12, d16, d20, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (54.782, 1.8, 1.7725),  # 1
        (23.79, 6.9, None),
        (-626.792, 1.6, 1.7725),
        (38.638, 0.5, None),
        (31.839, 3.9, 1.80518),  # 5
        (79.657, d6, None),
        (54.334, 1.45, 1.84666),
        (24.872, 0.12, None),
        (25.99, 4.0, 1.6968),
        (-193.042, 0.1, None),  # 10
        (33.276, 3.15, 1.6968),
        (-203.247, d12, None),
        (INF, 1.75, None),
        (-45.434, 2.1, 1.85026),
        (-22.412, 1.3, 1.60311),  # 15
        (51.298, d16, None),
        (151.346, 1.0, 1.71736),
        (26.62, 0.4, None),
        (29.218, 6.0, 1.58313),
        (-42.587, d20, None),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618198B1/example-4")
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
