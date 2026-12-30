"""Eyepiece for an electronic viewfinder, 3 elements, 16.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.81  # no value depends on it

POSITIONS = {  # d6
    1: (1.83,),
    2: (1.57,),
    3: (2.4,),
    4: (1.31,),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 0.00011, 1.16e-06, 0.0),
    3: (-1.14, -0.000194, 1.08e-06, -1.73e-08),
    6: (-0.943, 2.66e-05, 4.53e-08, -1.71e-10),
}  # fmt: skip


def rows(d6):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (82.89, 5.93, 1.694),  # 1
        (-10.11, 2.78, None),
        (-6.27, 1.75, 1.636),
        (-25.61, 0.23, None),
        (183.26, 6.56, 1.694),  # 5
        (-11.34, d6, None),
        (INF, 0.8, 1.492),
        (INF, 24.0, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10831016B2/example-3")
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
