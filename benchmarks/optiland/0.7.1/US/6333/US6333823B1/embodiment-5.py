"""Zoom lens, 9 elements, 7.47 to 21.11 mm, f/2.8 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.37  # no value depends on it

POSITIONS = {  # d2, d8, d9, d17, d21
    1: (2.142, 18.688, 10.541, 7.109, 0.000308),
    2: (11.85, 8.981, 2.223, 15.427, 0.00015),
    3: (11.747, 9.084, 0.963, 16.687, 0.000212),
}

ASPHERES = {  # surface: K, A4, A6
    10: (-1.0, -1.524e-05, -3.662e-07),
    16: (-1.0, -0.0001465, -2.765e-06),
}  # fmt: skip


def rows(d2, d8, d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (30.104, 5.471, 1.48749),  # 1
        (1165.916, d2, None),
        (28.004, 1.4, 1.834),
        (9.984, 4.036, None),
        (-25.841, 1.4, 1.804),  # 5
        (14.427, 2.198, None),
        (19.321, 2.601, 1.80518),
        (-131.192, d8, None),
        (INF, d9, None),
        (11.897, 2.8, 1.6691),  # 10
        (483.24, 0.1, None),
        (9.679, 2.9, 1.48749),
        (-63.43, 0.1, None),
        (27.029, 1.3, 1.80518),
        (6.763, 2.577, None),  # 15
        (15.397, 2.3, 1.6691),
        (18.175, d17, None),
        (73.642, 2.2, 1.75),
        (-43.715, 3.674, None),
        (INF, 1.4, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333823B1/embodiment-5")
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
