"""Viewfinder eyepiece, 3 elements, 24.16 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d7
    1: (12.19, 20.4),
    2: (15.6, 17.0),
    3: (16.75, 15.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.74842, 1.34893e-05, 5.02489e-08, 8.30892e-11),
    7: (2.30404, 5.59243e-05, -2.30758e-07, 2.88047e-09),
}  # fmt: skip


def rows(d1, d7):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (12.34, 7.2, 1.49171),
        (101.106, 3.5, None),
        (33.24, 1.3, 1.84666),
        (16.376, 2.6, None),  # 5
        (23.42, 7.7, 1.49171),
        (-23.295, d7, None),
        (INF, 0.0, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345139B2/example-2")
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
