"""Eyepiece for an electronic viewfinder, 4 elements, 14.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.74  # no value depends on it

POSITIONS = {  # d8
    1: (1.45,),
    2: (1.23,),
    3: (1.9,),
    4: (1.01,),
}

ASPHERES = {  # surface: K, A4
    2: (0.0, 0.000191),
    3: (-1.0, -0.000229),
    8: (0.0, 0.000171),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (22.07, 4.36, 1.535),  # 1
        (-9.92, 2.7, None),
        (-5.72, 3.11, 1.636),
        (-15.04, 0.22, None),
        (26.99, 3.49, 1.535),  # 5
        (-34.56, 0.23, None),
        (230.09, 3.67, 1.535),
        (-16.03, d8, None),
        (INF, 0.7, 1.492),
        (INF, 18.0, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10831016B2/example-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
out["dioptre_4"] = None  # this program cannot calculate it
print(json.dumps(out))
