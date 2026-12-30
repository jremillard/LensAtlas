"""Eyepiece, 3 elements, 82 to 75.53 mm. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4
    1: (1.479, 2.926),
    2: (0.676, 3.729),
    3: (3.215, 1.19),
}

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 2.228e-05, 6.083e-08),
    2: (0.0, 2.09e-05, 0.0),
    4: (0.0, 3.98e-05, -9.939e-09),
    6: (0.0, -8.289e-06, 1.429e-07),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (-28.54, 2.0, 1.58547),  # 1
        (241.887, d2, None),
        (20.74, 4.021, 1.49176),
        (-28.888, d4, None),
        (28.394, 5.5, 1.58547),  # 5
        (17.613, 15.23, None),
        (INF, 0.0, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6263168B1/embodiment-1")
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
