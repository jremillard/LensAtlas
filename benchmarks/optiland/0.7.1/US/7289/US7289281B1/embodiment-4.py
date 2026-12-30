"""Zoom projection lens, 12 elements, 16.74 to 27.83 mm, f/1.85 to 2.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.84  # no value depends on it

POSITIONS = {  # d6, d8, d11, d13, d21, d25
    1: (10.1, 21.36, 11.65, 6.91, 0.94, 23.53737),
    2: (5.8, 0.7, 0.15, 25.7, 18.61, 23.53161),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 7.403e-06, 4.648e-09, 1.287e-10, -5.312e-13, 1.045e-15),
    4: (-4.329, 3.14e-05, -8.824e-08, 4.914e-10, -1.821e-12, 3.347e-15),
}  # fmt: skip


def rows(d6, d8, d11, d13, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (34.61, 2.2, 1.76182),  # 1
        (21.69, 6.1, None),
        (50.0, 3.5, 1.52996),
        (24.36, 12.58, None),
        (-25.13, 1.6, 1.48749),  # 5
        (72.6, d6, None),
        (-298.89, 5.11, 1.7495),
        (-44.66, d8, None),
        (60.75, 3.47, 1.8061),
        (2621.93, 29.05, None),  # 10
        (INF, d11, None),
        (43.15, 3.4, 1.49699),
        (-124.34, d13, None),
        (-98.26, 1.0, 1.834),
        (16.52, 5.79, 1.48749),  # 15
        (-28.65, 3.13, None),
        (-14.58, 1.1, 1.834),
        (601.35, 5.51, 1.48749),
        (-18.1, 0.15, None),
        (183.89, 7.63, 1.48749),  # 20
        (-23.05, d21, None),
        (1068.17, 2.73, 1.80518),
        (-71.85, 2.0, None),
        (INF, 23.61, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289281B1/embodiment-4")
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
print(json.dumps(out))
