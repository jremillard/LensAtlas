"""Zoom lens, 10 elements, 2.35 to 92.79 mm, f/2.06 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.12  # no value depends on it

POSITIONS = {  # d5, d11, d16, d19, d21
    1: (0.65, 23.1, 7.31, 5.69, 1.247857),
    2: (16.49, 7.26, 3.5, 9.49, 1.248255),
    3: (22.65, 1.1, 10.8, 2.19, 1.246062),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    13: (-0.991076, -2.11851e-05, 0.0, 2.76243e-06, 0.0, -2.40692e-07),
    14: (-23.4787, -5.33175e-06, 0.0, 1.54483e-06, 0.0, -2.45265e-07),
}  # fmt: skip


def rows(d5, d11, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (36.609, 1.1, 1.84666),  # 1
        (19.994, 5.32, 1.696797),
        (-517.036, 0.2, None),
        (19.228, 1.95, 1.712995),
        (30.836, d5, None),  # 5
        (32.447, 0.6, 1.882997),
        (4.188, 2.04, None),
        (-29.415, 0.6, 1.712995),
        (8.471, 0.74, None),
        (7.381, 1.3, 1.92286),  # 10
        (14.649, d11, None),
        (INF, 1.1, None),
        (10.789, 2.55, 1.583126),
        (-31.463, 0.54, None),
        (9.849, 0.6, 1.84666),  # 15
        (7.483, d16, None),
        (13.608, 2.74, 1.563839),
        (-4.836, 0.7, 1.84666),
        (-8.38, d19, None),
        (INF, 2.13, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7420746B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
