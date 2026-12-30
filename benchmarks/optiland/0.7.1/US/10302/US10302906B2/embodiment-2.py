"""Eyepiece, 4 elements, 20.2 mm. Optiland 0.7.1.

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
    1: (2.73,),
    2: (1618.98,),
    5: (0.38,),
    6: (-0.87,),
    7: (-3.2,),
    8: (0.46,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.08, 3.8, 1.69),  # 1
    (-334.89, 0.1, None),
    (INF, 16.0, 1.78),
    (INF, 0.1, None),
    (12.46, 1.2, 1.63),  # 5
    (4.62, 1.0, None),
    (6.96, 5.0, 1.53),
    (-30.06, 0.2, None),
    (10.5, 3.4, 1.7),
    (9.0, 5.2, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302906B2/embodiment-2")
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
