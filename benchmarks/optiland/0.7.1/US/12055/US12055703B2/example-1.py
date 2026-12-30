"""Eyepiece for an electronic viewfinder, 2 elements, 21.89 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (15.794, 3.134),
    2: (16.232, 2.696),
    3: (16.762, 2.167),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000106325, 0.0, 0.0, 0.0),
    7: (0.0, -0.000295063, 8.34934e-06, -1.73516e-07, 1.81211e-09),
    8: (0.0, 9.1912e-05, 1.93888e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 0.7, 1.5231),  # 1
        (INF, 1.35, None),
        (INF, 0.8, 1.49171),
        (INF, d4, None),
        (-11.887, 1.7, 1.6355),  # 5
        (-61.5263, 0.1, None),
        (14.5041, 1.501, 1.5316),
        (-11.4468, d8, None),
        (INF, 0.8, 1.49171),
        (INF, 16.0, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12055703B2/example-1")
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
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
