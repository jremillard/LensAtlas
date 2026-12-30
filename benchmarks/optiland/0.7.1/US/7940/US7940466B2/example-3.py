"""Viewfinder eyepiece, 4 elements, 19.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.96  # no value depends on it

POSITIONS = {  # d7, d8
    1: (22.2, 1000.0),
    2: (23.0, -1000.0),
    3: (23.75, -333.333),
}

ASPHERES = {  # surface: K, A2, A4
    2: (0.0, -0.086, 0.000147),
}  # fmt: skip


def rows(d7, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (INF, 6.5, 1.52542),  # 1
        (8.455, 2.68, None),
        (-16.092, 1.2, 1.80518),
        (16.054, 11.14, 1.816),
        (-17.911, 1.53, None),  # 5
        (1023.85, 5.65, 1.48749),
        (-20.22, d7, None),
        (INF, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7940466B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
out["diopter_1"] = None  # this program cannot calculate it
out["diopter_2"] = None  # this program cannot calculate it
out["diopter_3"] = None  # this program cannot calculate it
print(json.dumps(out))
