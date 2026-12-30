"""Zoom lens, 8 elements, 28.9 to 77.19 mm, f/4.6 to 5.88. Optiland 0.7.1.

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
    1: (2.54, 16.44, 6.72, 39.38487),
    2: (12.17, 7.64, 5.37, 49.73435),
    3: (23.46, 1.5, 4.55, 56.93436),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 4.908e-05, 2.401e-07, 1.049e-09, 2.31e-11),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (37.76, 1.5, 1.84665),  # 1
        (29.12, 0.22, None),
        (29.85, 6.2, 1.69679),
        (140.64, d4, None),
        (103.86, 1.1, 1.69679),  # 5
        (11.59, 5.71, None),
        (-288.85, 1.0, 1.77249),
        (24.66, 0.12, None),
        (17.41, 3.0, 1.80518),
        (67.94, d10, None),  # 10
        (INF, 0.5, None),
        (18.2, 1.0, 1.84665),
        (10.59, 0.15, None),
        (10.82, 3.2, 1.69679),
        (-198.16, 4.93, None),  # 15
        (INF, d16, None),
        (-26.41, 2.0, 1.49171),
        (-19.8, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5859729A/numerical-example-4")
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
