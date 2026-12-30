"""Zoom lens, 7 elements, 2.85 to 8.27 mm, f/1.24 to 2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.14  # no value depends on it

POSITIONS = {  # d6, d7, d13, d15, d17
    1: (18.47, 8.48, 3.35, 4.01, 1.03376),
    2: (5.21, 4.84, 3.34, 7.66, 1.03678),
    3: (3.03, 1.2, 3.33, 11.31, 1.0362),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-1.7614, -3.01782e-05, -7.38647e-08, -3.1389e-08),
    9: (-1.53896, 7.98255e-05, -6.35391e-07, -2.20537e-08),
}  # fmt: skip


def rows(d6, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (31.612, 1.05, 1.883),  # 1
        (8.065, 5.62, None),
        (-28.881, 0.75, 1.60311),
        (13.568, 1.32, None),
        (15.702, 2.0, 1.92286),  # 5
        (39.527, d6, None),
        (INF, d7, None),
        (13.032, 3.09, 1.6935),
        (-43.33, 0.23, None),
        (12.047, 3.87, 1.48749),  # 10
        (-30.488, 0.15, None),
        (19.494, 0.9, 1.92286),
        (6.809, d13, None),
        (16.944, 1.76, 1.6968),
        (-31.298, d15, None),  # 15
        (INF, 2.0, 1.544),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8564887B2/example-1")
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
