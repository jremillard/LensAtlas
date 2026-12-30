"""Eyepiece, 4 elements, 16.65 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.83  # no value depends on it

POSITIONS = {  # d8
    1: (14.494,),
    2: (15.33,),
    3: (13.662,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0001271, -6.176e-06, 6.013e-07, -1.114e-08),
    3: (0.0, -0.0001168, 1.096e-06, -1.354e-08, -1.83e-10),
    4: (0.0, 0.0004346, 7.328e-07, 1.183e-08, -5.137e-10),
    5: (0.0, 0.0004651, 1.506e-06, -1.745e-08, 1.867e-10),
    8: (0.0, 0.0001161, 1.067e-06, -7.413e-09, 8.186e-11),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-7.731, 5.589, 1.63278),  # 1
        (-11.893, 0.104, None),
        (11.78, 5.939, 1.52538),
        (-11.718, 1.598, None),
        (-9.127, 1.768, 1.63278),  # 5
        (-763.903, 1.208, None),
        (-46.617, 4.393, 1.52538),
        (-10.427, d8, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9715085B2/embodiment-3")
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
