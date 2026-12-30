"""Zoom lens, 7 elements, 9 to 54 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d9, d10, d14
    1: (2.911, 27.594, 11.966, 25.282843),
    2: (19.091, 11.414, 12.297, 24.951753),
    3: (29.985, 0.52, 18.219, 19.030534),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.00020124, -2.1154e-06, 1.4744e-08),
    11: (0.0, -8.1624e-05, 5.1417e-07, 5.1314e-08),
    14: (0.0, 0.00013396, 2.507e-06, -7.6125e-09),
}  # fmt: skip


def rows(d5, d9, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (98.5525, 2.0, 1.80518),  # 1
        (28.7173, 8.4996, 1.60729),
        (-614.9359, 0.1348, None),
        (31.7354, 4.6994, 1.70154),
        (230.7893, d5, None),  # 5
        (-17.5438, 0.9, 1.883),
        (11.2089, 3.594, None),
        (-35.3635, 2.5, 1.84666),
        (-12.99, d9, None),
        (INF, d10, None),  # 10
        (-15.3941, 0.7, 1.84666),
        (-63.4565, 0.5694, None),
        (15.6213, 5.6, 1.60311),
        (-11.8455, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4925280A/embodiment-5")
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
