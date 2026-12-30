"""Zoom lens, 7 elements, 30.72 to 89.08 mm, f/4.9 to 7.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d13, d15
    1: (0.63, 2.72, 11.22, 6.271065),
    2: (9.12, 9.15, 4.78, 25.952396),
    3: (15.86, 11.93, 2.01, 45.584745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.97648, -3.67218e-05, 6.08182e-07, -4.14338e-09, 1.37136e-11),
    14: (-0.8301, 4.53482e-05, 3.02881e-07, -5.13003e-09, 1.58105e-11),
}  # fmt: skip


def rows(d4, d7, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (112.86, 2.88, 1.48749),  # 1
        (-112.456, 0.9, None),
        (-48.688, 1.25, 1.846659),
        (3922.99, d4, None),
        (16.449, 2.51, 1.575006),  # 5
        (132.325, 2.6, None),
        (INF, d7, None),
        (-14.719, 1.13, 1.834),
        (-37.979, 0.63, None),
        (151.609, 2.99, 1.48749),  # 10
        (-41.828, 0.63, None),
        (38.122, 4.9, 1.583126),
        (-15.675, d13, None),
        (-11.298, 2.51, 1.743198),
        (21159.428, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5587840A/example-8")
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
