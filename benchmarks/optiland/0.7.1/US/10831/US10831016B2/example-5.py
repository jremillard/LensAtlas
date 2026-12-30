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
EPD = 0.82  # no value depends on it

POSITIONS = {  # d6
    1: (1.99,),
    2: (1.72,),
    3: (2.57,),
    4: (1.46,),
}

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.000131, 0.0),
    3: (-2.04, -6.75e-05, 0.0),
    6: (-1.98, -3.38e-05, 4.01e-08),
}  # fmt: skip


def rows(d6):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (27.29, 6.08, 1.851),  # 1
        (-15.21, 3.19, None),
        (-9.53, 2.8, 1.651),
        (477.19, 0.3, None),
        (220.12, 7.13, 1.768),  # 5
        (-13.95, d6, None),
        (INF, 0.8, 1.492),
        (INF, 22.0, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10831016B2/example-5")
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
