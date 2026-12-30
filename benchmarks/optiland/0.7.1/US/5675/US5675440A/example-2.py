"""Zoom lens, 6 elements, 39.32 to 101.34 mm, f/4.66 to 9.21. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10
    1: (16.823, 8.465562),
    2: (8.742, 31.499285),
    3: (3.7, 68.536284),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.191e-05, -3.604e-07, -1.6744e-09, 2.4596e-14),
    6: (0.0, 4.5816e-05, 1.7651e-07, 1.2401e-09, -4.7294e-13),
}  # fmt: skip


def rows(d5, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (17.985, 2.0, 1.52542),  # 1
        (12.5295, 7.181, None),
        (49.6819, 1.5, 1.739998),
        (17.2812, 8.636, 1.571351),
        (-15.418, d5, None),  # 5
        (-39.7865, 0.05, 1.52288),
        (-80.004, 3.5, 1.575006),
        (-27.3153, 5.605, None),
        (-11.776, 1.6, 1.740999),
        (-40.0269, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5675440A/example-2")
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
