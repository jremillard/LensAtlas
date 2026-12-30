"""Solid plastic relay for endoscopes, TPX and polycarbonate, F/6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 2.175  # of the object
OBJECT_INDEX = 1.586

ASPHERES = {  # surface: K
    1: (-21.023,),
    2: (-1.002,),
    3: (-1.002,),
    4: (-21.023,),
    5: (-21.023,),
    6: (-1.002,),
    7: (-1.002,),
    8: (-21.023,),
    9: (-21.023,),
    10: (-1.002,),
    11: (-1.002,),
    12: (-21.023,),
    13: (-21.023,),
    14: (-1.002,),
    15: (-1.002,),
    16: (-21.023,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.713, 4.735, 1.548),  # 1
    (-3.761, 7.016, 1.466),
    (3.761, 4.735, 1.548),
    (-16.713, 4.35, 1.586),
    (16.713, 4.735, 1.548),  # 5
    (-3.761, 7.016, 1.466),
    (3.761, 4.735, 1.548),
    (-16.713, 4.35, 1.586),
    (16.713, 4.735, 1.548),
    (-3.761, 7.016, 1.466),  # 10
    (3.761, 4.735, 1.548),
    (-16.713, 4.35, 1.586),
    (16.713, 4.735, 1.548),
    (-3.761, 7.016, 1.466),
    (3.761, 4.735, 1.548),  # 15
    (-16.713, 2.175, 1.586),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5701200A/second-alternative")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = magnification(lens)
print(json.dumps(out))
