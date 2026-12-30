"""Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.57 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (25.93, 4.23, 1.55, 1.002032),
    2: (5.98, 12.53, 4.04, 1.006864),
    3: (1.0, 28.27, 4.79, 1.006237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.21, -0.0002446, -1.3274e-07, -8.1816e-08, 3.3658e-10),
    6: (-14.9562, 0.00058396, -3.6513e-05, 1.3443e-06, -5.2218e-08),
    7: (-0.1019, -0.00020316, -8.9653e-06, 3.2982e-07, -2.9683e-08),
    13: (0.0, -0.00069496, 4.8793e-05, -1.2248e-06, 1.9803e-08),
    14: (0.0, -0.0010925, 7.4952e-05, -1.9895e-06, 3.1831e-08),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-69.8941, 1.3, 1.8061),  # 1
        (7.269, 2.5479, None),
        (15.1334, 2.3332, 1.84666),
        (96.7893, d4, None),
        (INF, 0.8, None),  # 5
        (13.2514, 2.1225, 1.58913),
        (-31.862, 0.3846, None),
        (8.126, 3.5, 1.6779),
        (-28.9813, 2.0, 1.90366),
        (5.3172, 1.2001, None),  # 10
        (14.3446, 2.6, 1.72),
        (151.6777, d12, None),
        (10.845, 2.0893, 1.497),
        (32.1577, d14, None),
        (INF, 0.95, 1.54771),  # 15
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110187B2/embodiment-7")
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
