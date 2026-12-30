"""Zoom lens for compact cameras, 3 elements, 26.06 to 50.01 mm, f/11.24 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7
    1: (7.35, 35.51235),
    2: (10.97, 17.6079),
    3: (14.85, 7.526117),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000477, 1.76e-06, -4.26e-06, 7.84e-07, -2.06e-08, 0.0),
    5: (-1.126, -0.000161, -3.62e-05, 6.11e-06, -5.64e-07, 2.59e-08, -4.65e-10),
    6: (-0.653, -4.84e-05, -1.57e-06, 5.42e-08, -1.43e-09, 1.87e-11, -9.57e-14),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (-31.13, 1.4, 1.59),  # 1
        (66.6667, 1.3, None),
        (INF, 1.98, None),
        (46.89, 3.6, 1.492),
        (-8.0, d5, None),  # 5
        (-11.6279, 2.0, 1.535),
        (-700.15, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270867A/example-4")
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
