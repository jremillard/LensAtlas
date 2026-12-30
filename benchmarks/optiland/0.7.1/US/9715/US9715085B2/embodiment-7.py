"""Eyepiece, 4 elements, 15.93 mm. Optiland 0.7.1.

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
    1: (14.412,),
    2: (15.182,),
    3: (13.653,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0001817, 1.502e-05, -2.586e-07, 2.82e-09),
    3: (0.0, -0.000145, -3.489e-06, 8e-08, -1.007e-09),
    4: (0.0, 0.0004161, -4.326e-06, 7.561e-08, -8.003e-10),
    5: (0.0, 0.0003082, -7.022e-07, 6.635e-08, -4.05e-10),
    8: (0.0, 0.0001323, 3.607e-07, 2.447e-08, -1.391e-10),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-6.695, 4.346, 1.62133),  # 1
        (-11.405, 0.1, None),
        (9.716, 6.244, 1.52538),
        (-14.24, 1.827, None),
        (-9.366, 1.7, 1.62133),  # 5
        (588.235, 0.594, None),
        (222.5, 4.601, 1.52538),
        (-10.697, d8, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9715085B2/embodiment-7")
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
