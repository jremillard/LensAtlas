"""Zoom lens, 6 elements, 5.23 to 11.49 mm, f/2.7 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (9.35, 2.07, 3.27, 0.9991747),
    2: (4.51, 6.69, 1.84, 0.9992061),
    3: (1.69, 10.24, 1.48, 1.006293),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.823542, 0.000658857, 2.14593e-05, 7.90153e-08),
    6: (-0.348751, -0.000390199, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (26.604, 1.2, 1.6935),  # 1
        (3.586, 1.54, None),
        (5.99, 2.0, 1.76182),
        (11.113, d4, None),
        (INF, 0.5, None),  # 5
        (3.336, 2.0, 1.58913),
        (7.475, 0.5, 1.76182),
        (3.165, 0.55, None),
        (6.999, 1.6, 1.60311),
        (-11.947, d10, None),  # 10
        (20.535, 1.5, 1.48749),
        (-125.155, d12, None),
        (INF, 2.7, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943962B2/example-2")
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
