"""Eyepiece, 4 elements, 18.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.93  # no value depends on it

ASPHERES = {  # surface: K
    1: (-2.29,),
    2: (4.26,),
    3: (-1.86,),
    4: (-8.01,),
    5: (-11.62,),
    6: (-2.6,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.86, 5.0, 1.492),  # 1
    (-34.21, 3.2, None),
    (-4.75, 1.2, 1.582),
    (834.45, 1.8, None),
    (13.68, 5.9, 1.492),  # 5
    (-9.64, 0.1, None),
    (16.2, 4.3, 1.744),
    (25.0, 12.3, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10215978B2/embodiment-19")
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
