"""Projection zoom lens, 9 elements, 14.37 to 17.24 mm, f/1.58 to 1.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.71  # no value depends on it

POSITIONS = {  # d2, d6, d9, d16
    1: (8.29, 16.29, 7.08, 1.0),
    2: (7.27, 12.13, 8.89, 4.06),
    3: (7.97, 6.75, 9.74, 7.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.0644e-08, 0.0, 0.0, 0.0),
    4: (-0.5769, -1.9978e-05, -3.7924e-08, -6.716e-11, -1.497e-13),
    14: (0.0, 1.9114e-05, 7.0588e-08, 2.316e-10, 0.0),
}  # fmt: skip


def rows(d2, d6, d9, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (48.694, 1.8, 1.62299),  # 1
        (17.749, d2, None),
        (45.0, 2.2, 1.51633),
        (16.332, 7.83, None),
        (33.72, 4.0, 1.80518),  # 5
        (98.124, d6, None),
        (36.887, 5.6, 1.72342),
        (-24.965, 1.2, 1.69895),
        (-777.034, d9, None),
        (INF, 8.27, None),  # 10
        (-14.56, 1.6, 1.80518),
        (122.854, 0.8, None),
        (-98.298, 4.0, 1.58913),
        (-21.542, 1.13, None),
        (-2909.418, 6.2, 1.51633),  # 15
        (-17.032, d16, None),
        (34.29, 5.0, 1.58913),
        (-133.479, 6.0, None),
        (INF, 25.75, 1.51633),
        (INF, 3.35, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9110277B2/example-1")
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
