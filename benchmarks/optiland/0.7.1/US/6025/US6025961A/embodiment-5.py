"""Zoom lens for a digital camera, 5 elements, 7.2 to 20.9 mm, f/3.42 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (17.097, 3.0, 5.6541),
    2: (8.531, 8.031, 5.6572),
    3: (3.5, 16.594, 5.6465),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00014565, 8.6451e-07, 4.3653e-08, -5.1589e-10, -8.5722e-13),
    8: (0.0, -0.0014326, -2.9125e-05, -3.9276e-07, -8.1955e-10, -1.3919e-12),
    9: (0.0, -0.00030763, 2.6092e-05, 2.5298e-07, 3.567e-10, -1.737e-14),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (35.91, 1.501, 1.781),  # 1
        (5.36, 2.31, None),
        (7.325, 2.569, 1.80518),
        (10.08, d4, None),
        (INF, 1.5, None),  # 5
        (5.327, 4.423, 1.48749),
        (-27.754, 0.992, None),
        (-28.91, 2.022, 1.84666),
        (46.19, 1.051, None),
        (54.281, 2.135, 1.51823),  # 10
        (-135.673, d11, None),
        (INF, 4.0, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-5")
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
