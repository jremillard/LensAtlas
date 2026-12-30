"""Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 8.1. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d11
    1: (4.675, 10.793, 10.34773),
    2: (5.375, 5.366, 28.15073),
    3: (5.365, 2.04, 53.36985),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, 4.3908e-05, 6.397e-08, -8.3033e-10, -1.2806e-11, 2.2826e-13),
    8: (0.0, 4.2879e-05, 1.1443e-07, -2.6072e-10, -4.0034e-11, 0.0),
    10: (0.0, 5.2763e-06, 9.7538e-08, -4.6057e-09, 7.8205e-11, 1.3158e-13),
}  # fmt: skip


def rows(d4, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (30.116, 1.8, 1.5168),  # 1
        (372.674, 0.92, None),
        (-17.427, 1.0, 1.77551),
        (-88.486, d4, None),
        (24.246, 3.5, 1.5168),  # 5
        (-16.165, 2.0, None),
        (INF, d7, None),
        (-39.855, 4.0, 1.7552),
        (-32.3, 6.0, None),
        (-10.773, 1.044, 1.7495),  # 10
        (-36.126, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-24")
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
