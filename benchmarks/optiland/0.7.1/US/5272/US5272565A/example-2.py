"""Zoom lens, 14 elements, 36 to 131 mm, f/4.6 to 5.84. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d26, d28
    1: (1.5, 16.606, 1.0, 8.264101),
    2: (9.716, 7.738, 12.995, 8.264449),
    3: (16.382, 1.0, 31.724, 8.267552),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -4.3165e-06, 1.4391e-08, 8.6501e-12),
}  # fmt: skip


def rows(d5, d12, d26, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (456.8011, 1.8, 1.80518),  # 1
        (59.0618, 5.4, 1.6228),
        (-85.2994, 0.15, None),
        (30.3327, 3.2, 1.48749),
        (51.3541, d5, None),  # 5
        (-356.0846, 1.38, 1.7725),
        (30.1716, 3.0047, None),
        (-53.1657, 1.0, 1.8061),
        (19.2104, 4.1115, 1.84666),
        (-74.8936, 1.1862, None),  # 10
        (-23.8078, 1.0, 1.79952),
        (-41.4109, d12, None),
        (INF, 1.0, None),
        (25.9046, 4.3, 1.60311),
        (-39.5483, 0.15, None),  # 15
        (31.9683, 3.712, 1.48749),
        (-46.2491, 0.5398, None),
        (-30.0094, 1.0, 1.84666),
        (-327.066, 1.0, None),
        (INF, 21.0, 1.51633),  # 20
        (INF, 1.0, None),
        (96.8252, 9.9255, 1.5927),
        (-15.5755, 1.1, 1.8061),
        (-61.6343, 4.0168, None),
        (-14.4176, 2.03, 1.79952),  # 25
        (-41.2565, d26, None),
        (-120.3833, 4.6222, 1.48749),
        (-42.7695, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272565A/example-2")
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
