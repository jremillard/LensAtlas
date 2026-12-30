"""Eyepiece, 5 elements, 16.9 mm, f/2.253. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.84  # no value depends on it

ASPHERES = {  # surface: K
    1: (-2.293,),
    3: (-7.017,),
    4: (-2.174,),
    7: (1.267,),
    9: (-5.605,),
    10: (-2.152,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.483, 4.596, 1.713),  # 1
    (-64.19, 0.179, None),
    (13.918, 3.926, 1.632),
    (5.348, 2.103, None),
    (14.05, 6.695, 1.668),  # 5
    (-84.85, 0.129, None),
    (17.98, 4.6285, 1.4565),
    (-15.95, 0.0996, None),
    (10.36, 1.53, 1.649),
    (5.307, 3.26, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11300792B2/embodiment-4")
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
