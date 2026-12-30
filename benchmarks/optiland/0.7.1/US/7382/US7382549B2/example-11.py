"""Zoom lens, 10 elements, 6.5 to 62.6 mm, f/2.8 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18
    1: (0.3, 25.3, 6.3, 6.1),
    2: (12.4, 9.3, 7.2, 9.1),
    3: (21.0, 1.5, 16.3, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-1.198, -2.67e-05, -7.61e-07, 2.49e-08, 0.0),
    17: (0.0, -0.00023, 1.15e-05, -2.78e-07, -1.12e-09),
    18: (76.283, -0.000219, 1.16e-05, -2.89e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (36.01, 1.2, 1.84666),  # 1
        (24.94, 4.8, 1.497),
        (388.81, 0.1, None),
        (26.05, 3.1, 1.6228),
        (92.1, d5, None),  # 5
        (53.55, 1.0, 1.834),
        (7.8, 4.9, None),
        (-26.05, 0.9, 1.51823),
        (10.22, 2.7, 1.92286),
        (32.66, d10, None),  # 10
        (INF, 0.8, None),
        (12.32, 2.0, 1.58313),
        (-31.63, 0.4, None),
        (5.36, 2.2, 1.497),
        (19.56, 0.9, 1.72825),  # 15
        (4.38, d16, None),
        (13.15, 2.6, 1.58313),
        (-57.84, d18, None),
        (INF, 0.9, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7382549B2/example-11")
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
