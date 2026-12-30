"""Zoom lens, 8 elements, 38.54 to 79.1 mm, f/3.3 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d17
    1: (16.42, 10.18769),
    2: (10.37, 24.18271),
    3: (4.32, 52.92086),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.0, 1.991e-05, 1.037e-05, 2.569e-07, 3.371e-08, 4.131e-09, -1.085e-09, 2.448e-11, 2.265e-12),
    16: (0.0, 3.935e-05, 2.436e-05, 7.147e-07, 1.609e-08, 1.15e-08, -6.246e-10, 4.543e-11, 8.692e-12),
}  # fmt: skip


def rows(d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (18.64, 4.0, 1.5927),  # 1
        (19.12, 2.68, None),
        (-20.96, 0.8, 1.83481),
        (-111.37, 1.08, None),
        (-39.53, 3.68, 1.78472),  # 5
        (-20.81, 4.89, None),
        (INF, 0.96, None),
        (20.45, 4.0, 1.51633),
        (-15.04, 0.0, None),
        (-15.04, 3.0, 1.80518),  # 10
        (191.97, 0.77, None),
        (118.94, 3.88, 1.68893),
        (-22.98, d13, None),
        (-61.46, 4.0, 1.80518),
        (-18.71, 2.33, None),  # 15
        (-12.74, 1.5, 1.834),
        (904.57, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5000549A/example-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
