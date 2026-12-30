"""Zoom lens, 10 elements, 6.7 to 50.44 mm, f/1.44 to 2.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19, d25
    1: (0.7, 18.875, 4.812, 3.503, 0.009951),
    2: (10.815, 8.76, 2.591, 5.724, 0.01003),
    3: (18.075, 1.5, 6.626, 1.69, 0.009227),
}

ASPHERES = {  # surface: K, A4, A6
    12: (-0.4612, -1.0978e-05, -4.8118e-08),
    18: (-0.3882, -0.00022709, 4.0034e-08),
}  # fmt: skip


def rows(d5, d10, d17, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (53.9356, 1.5, 1.84666),  # 1
        (28.6454, 4.8, 1.56873),
        (-103.651, 0.15, None),
        (20.953, 3.45, 1.60311),
        (55.335, d5, None),  # 5
        (35.1277, 1.1, 1.6968),
        (7.6963, 2.9, None),
        (-9.811, 1.0, 1.60311),
        (12.3932, 2.0, 1.84666),
        (99.8484, d10, None),  # 10
        (INF, 1.5, None),
        (13.9316, 3.5, 1.6968),
        (-51.9617, 0.2, None),
        (11.253, 2.5, 1.60311),
        (30.6895, 0.62, None),  # 15
        (-192.3609, 1.21, 1.84666),
        (11.1804, d17, None),
        (12.306, 3.3, 1.56873),
        (-20.0283, d19, None),
        (INF, 1.0, 1.51633),  # 20
        (INF, 0.7, None),
        (INF, 5.86, 1.54771),
        (INF, 1.21, None),
        (INF, 0.6, 1.48749),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-11")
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
