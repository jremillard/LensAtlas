"""Eyepiece for an electronic viewfinder, 3 elements, 18.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6
    1: (1.61,),
    2: (1.26,),
    3: (2.35,),
    4: (0.91,),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-2.04, -8.12e-06, 0.0),
    3: (-1.06, 3.6e-05, -1.2e-06),
    6: (-1.84, -6.06e-05, 5.62e-08),
}  # fmt: skip


def rows(d6):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (57.01, 5.17, 1.694),  # 1
        (-10.79, 2.28, None),
        (-7.39, 2.8, 1.636),
        (-31.15, 0.96, None),
        (489.04, 6.5, 1.532),  # 5
        (-11.46, d6, None),
        (INF, 0.8, 1.492),
        (INF, 24.0, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10831016B2/example-6")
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
