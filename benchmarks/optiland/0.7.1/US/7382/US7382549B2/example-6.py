"""Zoom lens, 9 elements, 6.5 to 62.6 mm, f/2.8 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17
    1: (0.8, 26.4, 8.0, 3.7),
    2: (17.2, 9.1, 10.8, 7.3),
    3: (26.9, 1.5, 26.7, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.519, -0.00018, -3.29e-06, 1.9e-07, -8.64e-09),
    12: (0.0, -8.27e-05, -2.1e-06, 1.13e-07, -6.56e-09),
    16: (0.0, -0.00092, 2.48e-06, -2.85e-07, -4.99e-08),
    17: (0.0, -0.00108, 2.08e-05, -1.4e-06, 7.26e-10),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (28.32, 1.0, 1.84666),  # 1
        (18.21, 5.1, 1.58267),
        (-170.41, d3, None),
        (-45.4, 0.9, 1.883),
        (11.39, 3.0, None),  # 5
        (-16.65, 0.9, 1.883),
        (237.3, 0.3, None),
        (37.64, 2.1, 1.92286),
        (-30.87, d9, None),
        (INF, 0.8, None),  # 10
        (16.54, 2.2, 1.6935),
        (-25.07, 0.2, None),
        (6.16, 3.2, 1.497),
        (16.22, 0.8, 1.80518),
        (4.91, d15, None),  # 15
        (25.09, 2.1, 1.58913),
        (-26.13, d17, None),
        (INF, 0.9, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.6, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7382549B2/example-6")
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
