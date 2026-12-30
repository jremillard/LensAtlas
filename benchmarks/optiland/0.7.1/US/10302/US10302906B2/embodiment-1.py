"""Eyepiece, 4 elements, 20.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    1: (1.76,),
    5: (21.49,),
    6: (22.9,),
    7: (-1.11,),
    8: (-28.26,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.39, 2.8, 1.63),  # 1
    (INF, 0.1, None),
    (INF, 14.6, 1.85),
    (INF, 0.1, None),
    (39.25, 1.1, 1.65),  # 5
    (38.53, 0.6, None),
    (12.56, 3.5, 1.77),
    (-33.89, 0.7, None),
    (-18.76, 1.0, 1.78),
    (11.65, 5.9, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302906B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
