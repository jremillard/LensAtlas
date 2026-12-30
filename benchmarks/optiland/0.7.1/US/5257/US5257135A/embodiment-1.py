"""Zoom lens, 6 elements, 36 to 102 mm, f/4.6 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (1.5, 23.746, 48.61),
    2: (11.191, 11.644, 60.71431),
    3: (23.087, 1.5, 70.8603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 3.3544e-06, 7.8484e-10, 5.3597e-12, 0.0, 0.0),
    5: (0.0, 5.0819e-05, -3.8338e-07, 2.5316e-09, -1.01e-11, 2.52e-14),
    7: (0.0, -8.3211e-05, 1.2892e-07, -1.3908e-09, -2.34e-11, 4.95e-14),
    8: (0.0, -6.6437e-05, 5.4445e-08, -2.2886e-09, -4.0326e-13, 1.3579e-14),
    10: (0.0, -1.5813e-05, 3.266e-08, -1.6036e-09, 1.0807e-11, -2.9497e-14),
    12: (0.0, 6.3377e-05, -5.3618e-08, -1.0424e-09, 0.0, 0.0),
    13: (0.0, 0.00011598, 2.7162e-07, 1.2312e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (1065.382, 2.5, 1.762),  # 1
        (46.461, 2.2, None),
        (36.078, 6.3, 1.6583),
        (-69.949, d4, None),
        (-42.412, 1.5, 1.7545),  # 5
        (18.355, 4.7, None),
        (50.487, 4.0, 1.7552),
        (-762.23, d8, None),
        (INF, 2.5, None),
        (15.99, 6.5, 1.618),  # 10
        (-72.84, 5.45, None),
        (-37.494, 4.7, 1.84666),
        (219.147, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257135A/embodiment-1")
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
