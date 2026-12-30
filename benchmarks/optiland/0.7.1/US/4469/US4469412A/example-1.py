"""Zoom lens, 8 elements, 1 to 1.889 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16
    1: (1.075, 1.143413),
    2: (0.454, 1.371821),
    3: (0.031, 1.665687),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.19528, -0.79827, 2.5129, -0.11062),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (7.2406, 0.078, 1.55963),  # 1
        (0.6019, 0.188, None),
        (1.25, 0.083, 1.49171),
        (1.25, 0.004, None),
        (0.8983, 0.072, 1.69895),  # 5
        (1.4305, d6, None),
        (1.0198, 0.08, 1.60311),
        (-8.9645, 0.004, None),
        (0.6294, 0.081, 1.51633),
        (1.7542, 0.085, None),  # 10
        (0.6201, 0.063, 1.51633),
        (1.01, 0.035, None),
        (27.7494, 0.086, 1.80518),
        (0.4672, 0.161, None),
        (2.2658, 0.064, 1.6668),  # 15
        (-1.3509, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4469412A/example-1")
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
