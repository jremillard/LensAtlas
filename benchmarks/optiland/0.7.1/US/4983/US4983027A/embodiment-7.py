"""Zoom lens, 11 elements, 36.2 to 97.8 mm, f/4.5 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20
    1: (2.0, 14.849, 8.531114),
    2: (8.885, 7.964, 24.37396),
    3: (14.083, 2.766, 47.75199),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.00036797, 6.5573e-08, -1.4327e-07, -6.9498e-11, 3.0588e-12),
    16: (0.0, 5.5671e-05, 6.7461e-08, -1.336e-08, 2.05e-10, -1.0217e-12),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (50.455, 1.5, 1.84666),  # 1
        (27.773, 2.7, 1.5168),
        (82.0356, 0.15, None),
        (17.229, 3.0, 1.5168),
        (55.195, d5, None),  # 5
        (-50.145, 1.1, 1.7725),
        (10.885, 0.594, None),
        (11.355, 1.8, 1.84666),
        (29.444, 1.0, None),
        (88.7, 1.6, 1.4914),  # 10
        (-29.261, 0.666, None),
        (-30.017, 1.0, 1.80518),
        (24.395, 1.391, None),
        (28.165, 2.7, 1.671),
        (-10.626, d15, None),  # 15
        (-45.79, 2.5, 1.4914),
        (-24.336, 1.932, None),
        (-13.83, 1.5, 1.7545),
        (63.287, 2.5, 1.84666),
        (-5498.128, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983027A/embodiment-7")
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
