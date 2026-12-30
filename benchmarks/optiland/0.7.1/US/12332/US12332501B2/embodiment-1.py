"""Eyepiece, 6 elements, 15.45 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.77  # no value depends on it

ASPHERES = {  # surface: K
    1: (-23.64223,),
    2: (2.346406,),
    3: (-1.502489,),
    4: (-29.96748,),
    5: (-5.644118,),
    6: (-0.8523651,),
    7: (0.2317208,),
    8: (-67.15394,),
    9: (-868.2302,),
    10: (-1.82642,),
    11: (-2.258119,),
    12: (-0.384136,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (33.06545, 6.632873, 1.729164),  # 1
    (-28.27888, 1.053178, None),
    (-9.195501, 2.001998, 1.639727),
    (-24.29432, 0.1084755, None),
    (-45.76347, 3.757742, 1.740999),  # 5
    (-14.11227, 0.09999886, None),
    (15.25145, 6.408605, 1.816001),
    (330.2366, 0.9932179, None),
    (-86.7479, 1.999999, 1.66059),
    (14.4985, 0.3477096, None),  # 10
    (14.92282, 2.142428, 1.802793),
    (9.994115, 4.037318, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12332501B2/embodiment-1")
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
