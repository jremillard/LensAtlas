"""Eyepiece, 4 elements, 19.9 mm. Optiland 0.7.1.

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
    1: (1.89,),
    5: (1.13,),
    6: (-0.67,),
    7: (-3.51,),
    8: (-4.71,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.24, 2.8, 1.69),  # 1
    (INF, 0.1, None),
    (INF, 16.0, 1.81),
    (INF, 0.1, None),
    (12.16, 1.8, 1.63),  # 5
    (4.81, 1.0, None),
    (7.98, 6.1, 1.74),
    (-17.54, 1.4, None),
    (-44.39, 1.5, 1.69),
    (18.16, 4.7, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302906B2/embodiment-3")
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
