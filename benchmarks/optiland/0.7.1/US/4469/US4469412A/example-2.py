"""Zoom lens, 8 elements, 1 to 1.893 mm, f/4. Optiland 0.7.1.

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
    1: (1.183, 1.091756),
    2: (0.495, 1.312243),
    3: (0.034, 1.591803),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.13777, -0.002872, -1.56775, 0.426359),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (4.4342, 0.069, 1.6223),  # 1
        (0.6506, 0.215, None),
        (1.9345, 0.078, 1.49171),
        (1.7857, 0.003, None),
        (0.9298, 0.0871, 1.68893),  # 5
        (1.5693, d6, None),
        (1.2556, 0.077, 1.6968),
        (-7.5419, 0.003, None),
        (0.6695, 0.073, 1.60311),
        (1.3409, 0.096, None),  # 10
        (0.6362, 0.073, 1.51633),
        (1.798, 0.041, None),
        (7.9597, 0.069, 1.80518),
        (0.4573, 0.187, None),
        (9.4424, 0.057, 1.72825),  # 15
        (-1.452, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4469412A/example-2")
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
