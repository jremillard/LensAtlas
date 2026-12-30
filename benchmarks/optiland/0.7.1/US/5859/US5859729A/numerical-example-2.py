"""Zoom lens, 8 elements, 28.9 to 77.19 mm, f/4.57 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (2.23, 16.41, 5.09, 39.43904),
    2: (10.82, 7.74, 3.96, 49.24349),
    3: (20.92, 1.5, 3.15, 56.29744),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 6.365e-05, 1.177e-07, 5.752e-09, -2.328e-11),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (36.17, 1.5, 1.84665),  # 1
        (26.55, 0.18, None),
        (27.01, 6.7, 1.71299),
        (134.87, d4, None),
        (108.06, 1.1, 1.71299),  # 5
        (11.22, 4.73, None),
        (-133.04, 1.0, 1.71299),
        (25.37, 0.12, None),
        (16.87, 3.0, 1.76182),
        (78.12, d10, None),  # 10
        (INF, 0.5, None),
        (18.89, 3.15, 1.71999),
        (-18.17, 0.15, None),
        (-17.41, 1.0, 1.78472),
        (-949.72, 4.88, None),  # 15
        (INF, d16, None),
        (-49.86, 1.5, 1.49171),
        (-27.09, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5859729A/numerical-example-2")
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
out["f1"] = None  # this program cannot calculate it
out["f2"] = None  # this program cannot calculate it
out["f3"] = None  # this program cannot calculate it
out["f4"] = None  # this program cannot calculate it
print(json.dumps(out))
