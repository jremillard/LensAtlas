"""Eyepiece, 4 elements, 15.69 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.78  # no value depends on it

POSITIONS = {  # d8
    1: (14.635,),
    2: (15.377,),
    3: (13.896,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0003108, 5.082e-06, -5.033e-07, 1.325e-08),
    3: (0.0, -0.0004201, 2.37e-06, 1.952e-08, -4.422e-10),
    4: (0.0, 0.0005559, -1.453e-06, 6.833e-08, 7.113e-11),
    5: (0.0, 0.0003788, 1.427e-06, -1.306e-08, 7.963e-10),
    8: (0.0, 9.304e-05, 1.651e-06, -1.311e-08, 2.71e-10),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-7.757, 4.46, 1.62133),  # 1
        (-20.458, 0.098, None),
        (9.671, 6.584, 1.52538),
        (-8.671, 1.689, None),
        (-8.39, 1.666, 1.62133),  # 5
        (-44.103, 0.931, None),
        (-27.233, 3.944, 1.52538),
        (-9.547, d8, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9715085B2/embodiment-4")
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
