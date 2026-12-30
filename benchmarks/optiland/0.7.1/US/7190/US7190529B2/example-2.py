"""Zoom lens, 11 elements, 4.3 to 46.1 mm, f/2.8 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21
    1: (0.5, 13.86, 10.06, 1.24, 2.83),
    2: (10.72, 3.72, 3.17, 4.81, 6.15),
    3: (21.38, 1.5, 0.8, 11.33, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 0.00019053, 1.103e-07, 3.29181e-08, -5.208e-10),
    13: (0.0, 8.63126e-06, -1.75048e-06, 2.90637e-07, -4.89875e-09),
    14: (0.0, 0.000371933, 3.1763e-06, 4.16894e-07, -4.32092e-09),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (48.31, 1.2, 1.84666),  # 1
        (25.445, 5.44, 1.48749),
        (1354.174, 0.5, None),
        (25.997, 3.83, 1.816),
        (96.489, d5, None),  # 5
        (69.782, 1.0, 1.883),
        (6.25, 3.62, None),
        (-18.401, 0.9, 1.58313),
        (11.928, 1.26, None),
        (26.362, 2.42, 1.84666),  # 10
        (-29.463, d11, None),
        (INF, d12, None),
        (7.321, 2.44, 1.58913),
        (17.328, 0.71, None),
        (13.553, 3.42, 1.84666),  # 15
        (6.447, 5.48, 1.497),
        (-7.601, 1.64, None),
        (-5.45, 0.9, 1.801),
        (-12.512, d19, None),
        (13.371, 2.8, 1.48749),  # 20
        (-27.604, d21, None),
        (INF, 0.85, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.59, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7190529B2/example-2")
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
