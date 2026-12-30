"""Zoom lens, 6 elements, 28.12 to 56.29 mm, f/4 to 8.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (9.39, 6.858179),
    2: (4.24, 20.29418),
    3: (1.3, 35.61193),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001749, 2.909e-06, -1.368e-08, 0.0),
    10: (0.0, -5.095e-05, 2.568e-07, -9.24e-09, 2.506e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (13.91, 1.63, 1.517417),  # 1
        (16.6, 0.76, None),
        (-148.98, 1.38, 1.6779),
        (103.5, 3.04, None),
        (50.9, 1.25, 1.84666),  # 5
        (21.14, 1.19, None),
        (26.78, 3.39, 1.583126),
        (-11.21, d8, None),
        (-30.61, 2.63, 1.6727),
        (-18.88, 4.13, None),  # 10
        (-10.31, 1.38, 1.743198),
        (-83.96, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5757556A/example-1")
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
