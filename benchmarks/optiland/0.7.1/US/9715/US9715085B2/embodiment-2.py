"""Eyepiece, 4 elements, 16 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8
    1: (15.202,),
    2: (15.98,),
    3: (14.434,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0002363, 2.01e-05, -4.108e-07, 1.124e-08),
    3: (0.0, -0.0001392, -3.733e-06, 8.004e-08, -9.368e-10),
    4: (0.0, 0.0004224, -4.805e-06, 8.716e-08, -8.254e-10),
    5: (0.0, 0.0002128, 3.806e-08, 6.958e-08, -4.402e-10),
    8: (0.0, 0.0001065, 8.161e-07, 2.316e-08, -7.34e-11),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-6.128, 4.177, 1.63278),  # 1
        (-10.807, 0.1, None),
        (9.591, 6.38, 1.52538),
        (-13.875, 2.042, None),
        (-9.285, 1.7, 1.63278),  # 5
        (-50.19, 0.596, None),
        (-40.361, 3.972, 1.52538),
        (-10.045, d8, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9715085B2/embodiment-2")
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
