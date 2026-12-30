"""Zoom lens, 8 elements, 9 to 50 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19
    1: (0.2, 0.8, 45.163, 11.99997),
    2: (25.88, 11.899, 8.384, 12.0),
    3: (41.094, 2.139, 2.93, 11.99992),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-84.0968, 1.5136e-05, -3.8724e-09, -3.7223e-09),
    16: (-0.6558, -4.2179e-05, -2.5964e-07, 6.9289e-09),
}  # fmt: skip


def rows(d4, d8, d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (50.5344, 1.9, 1.78472),  # 1
        (32.3183, 1.2, None),
        (33.8648, 11.0, 1.6968),
        (-1865.6796, d4, None),
        (130.1436, 1.53, 1.51633),  # 5
        (14.1888, 6.12, None),
        (-21.8168, 1.53, 1.51633),
        (986.8691, d8, None),
        (79.8279, 2.68, 1.84666),
        (1469.7618, d10, None),  # 10
        (INF, 0.5344, None),
        (18.2634, 4.853, 1.834),
        (-79.1152, 4.0255, None),
        (-16.9639, 1.5, 1.76182),
        (12.1418, 0.4003, None),  # 15
        (13.8101, 4.8887, 1.6968),
        (-11.9902, 1.0, None),
        (INF, 5.3, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-24")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
