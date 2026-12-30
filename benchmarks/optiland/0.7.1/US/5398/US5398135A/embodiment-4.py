"""Zoom lens, 7 elements, 38.7 to 102.9 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.83, 6.9942),
    2: (8.4, 29.37511),
    3: (3.8, 66.23219),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.674107, 8.47055e-06, 4.80354e-08, -7.79053e-10, 2.88322e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (20.437, 2.64, 1.53614),  # 1
        (216.271, 1.13, None),
        (-22.663, 1.5, 1.87128),
        (67.208, 2.66, None),
        (-127.516, 5.0, 1.49045),  # 5
        (-26.004, 0.1, None),
        (27.374, 3.44, 1.456),
        (-20.23, d8, None),
        (-60.741, 3.17, 1.53957),
        (-17.015, 2.23, None),  # 10
        (-17.037, 1.5, 1.755),
        (-199.524, 3.87, None),
        (-14.25, 1.5, 1.456),
        (-45.566, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398135A/embodiment-4")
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
