"""Eyepiece, 4 elements, 16.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K
    1: (-1.19,),
    2: (-0.92,),
    3: (-3.47,),
    4: (0.69,),
    5: (-5.35,),
    6: (-31.94,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.23, 6.8, 1.743),  # 1
    (-10.04, 1.0, None),
    (-5.17, 1.2, 1.689),
    (13.71, 2.2, None),
    (12.57, 4.9, 1.694),  # 5
    (-18.89, 0.2, None),
    (15.06, 4.0, 1.623),
    (20.0, 7.4, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10215978B2/embodiment-15")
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
