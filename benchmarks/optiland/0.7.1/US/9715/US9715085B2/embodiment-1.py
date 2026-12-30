"""Eyepiece, 4 elements, 16.01 mm. Optiland 0.7.1.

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
    1: (14.424,),
    2: (15.194,),
    3: (13.654,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0005818, 2.065e-05, -5.04e-07, 1.996e-08),
    3: (0.0, -0.0004635, 2.405e-06, -1.404e-08, -4.128e-10),
    4: (0.0, 0.0006187, -2.784e-06, 4.633e-08, -1.025e-10),
    5: (0.0, 0.0003351, 1.164e-06, 6.606e-09, 5.481e-10),
    8: (0.0, 7.655e-05, 2.2e-06, -1.626e-08, 2.334e-10),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-5.936, 3.736, 1.62133),  # 1
        (-15.838, 0.1, None),
        (8.966, 6.342, 1.52538),
        (-9.409, 2.26, None),
        (-8.408, 1.7, 1.62133),  # 5
        (-42.864, 0.5, None),
        (-41.54, 4.425, 1.52538),
        (-9.64, d8, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9715085B2/embodiment-1")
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
