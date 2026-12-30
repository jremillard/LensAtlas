"""Zoom lens, 14 elements, 30 to 100.01 mm, f/3.8 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d2, d5, d10, d19, d25
    1: (1.1, 10.06, 2.92, 12.9, 4.977735),
    2: (3.17, 7.99, 15.02, 4.99, 22.480967),
    3: (8.13, 3.02, 25.61, 1.58, 43.129482),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (2.79, 4.36e-05, 3.06e-08, 7.74e-10),
}  # fmt: skip


def rows(d2, d5, d10, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-75.51, 2.5, 1.48749),  # 1
        (-60.06, d2, None),
        (-86.13, 2.0, 1.76182),
        (-46.48, 1.3, 1.63854),
        (37.68, d5, None),  # 5
        (28.74, 1.0, 1.84666),
        (20.87, 3.8, 1.48749),
        (-2684.27, 0.3, None),
        (36.29, 2.8, 1.60311),
        (-217.74, d10, None),  # 10
        (INF, 1.5, None),
        (-18.69, 0.87, 1.64769),
        (-126.83, 2.0, None),
        (-485.52, 0.7, 1.48749),
        (45.24, 1.8, 1.84666),  # 15
        (-40.48, 4.97, None),
        (40.96, 1.1, 1.84666),
        (13.82, 5.9, 1.58313),
        (-23.92, d19, None),
        (-31.77, 3.2, 1.84666),  # 20
        (-19.52, 0.2, None),
        (-23.46, 1.3, 1.7432),
        (-245.47, 3.9, None),
        (-23.35, 1.5, 1.72),
        (-226.34, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-13")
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
