"""Zoom lens, 6 elements, 9 to 45 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d6, d8, d13
    1: (3.243, 6.089, 32.358, 23.508918),
    2: (23.018, 6.968, 11.704, 23.509139),
    3: (35.638, 3.45, 2.601, 23.50905),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00013336, 9.1871e-07, -1.2263e-08),
    7: (0.0, -2.463e-05, 6.2366e-07, -6.2821e-09),
    13: (0.0, 0.00013312, 4.018e-07, 1.9204e-08),
}  # fmt: skip


def rows(d4, d6, d8, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (36.1613, 2.0, 1.80518),  # 1
        (23.6799, 2.221, None),
        (25.5077, 9.2, 1.60729),
        (-181.6475, d4, None),
        (-23.269, 0.9996, 1.883),  # 5
        (14.686, d6, None),
        (-33.0589, 2.5031, 1.84666),
        (-16.2936, d8, None),
        (INF, 11.8234, None),
        (40.4965, 0.9998, 1.84666),  # 10
        (15.7317, 0.5685, None),
        (11.282, 7.5639, 1.60311),
        (-19.6041, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4995707A/embodiment-10")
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
