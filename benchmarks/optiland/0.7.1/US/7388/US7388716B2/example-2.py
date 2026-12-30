"""Zoom lens, 7 elements, 5.9 to 16.89 mm, f/3.6 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (10.373, 5.403, 0.923),
    2: (1.37, 7.547, 4.441),
    3: (1.231, 14.969, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00041223923, -7.7261865e-05, 5.6730025e-06, -4.4555849e-07),
    6: (0.0, -0.00084276431, -2.6657178e-05, -3.7958002e-06, 5.4324697e-08),
    13: (0.0, -0.00031597479, 1.0345993e-07, 3.1414158e-07, -9.3589935e-09),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (17.369, 0.8, 1.95),  # 1
        (4.228, 1.208, None),
        (5.986, 1.161, 1.96771),
        (10.101, d4, None),
        (INF, 0.0, None),  # 5
        (4.678, 1.972, 1.93741),
        (-8.488, 0.71, 1.6804),
        (3.227, 0.611, None),
        (12.031, 0.75, 1.6166),
        (-51.127, d10, None),  # 10
        (-10.276, 0.7, 1.96316),
        (-23.992, 0.1, None),
        (13.168, 1.986, 1.68942),
        (-11.674, d14, None),
        (INF, 0.5, 1.54426),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),
        (INF, 0.8, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7388716B2/example-2")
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
