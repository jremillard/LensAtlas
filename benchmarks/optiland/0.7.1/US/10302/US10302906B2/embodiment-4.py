"""Eyepiece, 4 elements, 21.1 mm. Optiland 0.7.1.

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
    1: (-1.8,),
    2: (-9.77,),
    5: (-0.27,),
    6: (-0.83,),
    7: (-2.59,),
    8: (-8.33,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.03, 2.3, 1.68),  # 1
    (13.64, 1.3, None),
    (INF, 16.0, 1.81),
    (INF, 0.1, None),
    (8.07, 2.3, 1.63),  # 5
    (4.35, 1.2, None),
    (6.12, 7.5, 1.53),
    (-20.2, 0.5, None),
    (15.22, 2.0, 1.69),
    (11.22, 9.6, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302906B2/embodiment-4")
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
