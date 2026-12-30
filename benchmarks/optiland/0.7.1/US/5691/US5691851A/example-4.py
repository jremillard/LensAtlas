"""Zoom lens, 14 elements, 35 to 110.12 mm, f/3.7 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d5, d8, d10, d19, d25
    1: (6.86, 0.93, 2.26, 15.29, 5.275056),
    2: (3.28, 4.5, 19.08, 6.95, 18.344936),
    3: (0.94, 6.85, 23.81, 1.24, 46.554408),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.377, 1.57e-05, 3.17e-08, -8.36e-10),
}  # fmt: skip


def rows(d5, d8, d10, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-209.03, 1.3, 1.804),  # 1
        (127.91, 0.41, None),
        (143.81, 3.0, 1.80518),
        (-90.07, 1.1, 1.66998),
        (50.47, d5, None),  # 5
        (36.53, 1.0, 1.84666),
        (25.31, 3.8, 1.48749),
        (-1105.62, d8, None),
        (36.04, 3.2, 1.56873),
        (-160.41, d10, None),  # 10
        (INF, 1.3, None),
        (-21.36, 0.87, 1.64769),
        (-289.38, 2.0, None),
        (-78.97, 0.78, 1.48749),
        (46.97, 2.1, 1.84666),  # 15
        (-48.67, 5.6, None),
        (32.95, 1.1, 1.84666),
        (14.36, 5.5, 1.58313),
        (-27.03, d19, None),
        (-30.81, 3.5, 1.84666),  # 20
        (-19.27, 0.2, None),
        (-30.53, 1.3, 1.8061),
        (-115.65, 4.89, None),
        (-18.03, 1.5, 1.7859),
        (-118.71, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-4")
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
