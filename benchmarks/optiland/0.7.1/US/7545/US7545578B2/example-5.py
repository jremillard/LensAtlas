"""Zoom projection lens, 12 elements, 16.74 to 24.8 mm, f/1.85 to 2.32. Optiland 0.7.1.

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

POSITIONS = {  # d8, d11, d13, d21, d26
    1: (45.28, 1.0, 2.98, 1.98, 9.157621),
    2: (16.72, 4.25, 6.7, 23.57, 9.165009),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 5.198e-05, -1.738e-07, 5.671e-10, -1.123e-12, 1.127e-15),
    4: (-4.329, 5.904e-05, -1.937e-07, 5.736e-10, -1.251e-12, 1.377e-15),
}  # fmt: skip


def rows(d8, d11, d13, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (40.56, 2.2, 1.6968),  # 1
        (21.82, 6.89, None),
        (166.43, 3.0, 1.52996),
        (35.72, 11.71, None),
        (-28.9, 1.6, 1.48749),  # 5
        (58.39, 4.22, None),
        (153.32, 5.56, 1.834),
        (-53.07, d8, None),
        (45.25, 4.3, 1.6968),
        (-850.27, 27.2, None),  # 10
        (INF, d11, None),
        (63.68, 1.99, 1.51633),
        (-5116.25, d13, None),
        (-47.54, 1.0, 1.834),
        (21.53, 5.97, 1.48749),  # 15
        (-22.4, 2.8, None),
        (-17.43, 1.1, 1.834),
        (-172.76, 4.28, 1.48749),
        (-21.72, 4.16, None),
        (572.64, 7.36, 1.48749),  # 20
        (-26.13, d21, None),
        (46.4, 3.43, 1.72151),
        (271.81, 2.0, None),
        (INF, 28.0, 1.51633),
        (INF, 18.0, 1.80518),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7545578B2/example-5")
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
