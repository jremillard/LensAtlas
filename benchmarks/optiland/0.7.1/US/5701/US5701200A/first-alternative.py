"""Solid plastic relay for endoscopes, polystyrene and acrylic, F/7.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.18  # no value depends on it
DISTANCE = 2.175  # of the object
OBJECT_INDEX = 1.49

ASPHERES = {  # surface: K
    1: (-1.047,),
    2: (-2.12,),
    3: (-2.12,),
    4: (-1.047,),
    5: (-1.047,),
    6: (-2.12,),
    7: (-2.12,),
    8: (-1.047,),
    9: (-1.047,),
    10: (-2.12,),
    11: (-2.12,),
    12: (-1.047,),
    13: (-1.047,),
    14: (-2.12,),
    15: (-2.12,),
    16: (-1.047,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.841, 3.839, 1.548),  # 1
    (-3.243, 12.972, 1.59),
    (3.243, 3.839, 1.548),
    (-1.841, 4.35, 1.49),
    (1.841, 3.839, 1.548),  # 5
    (-3.243, 12.972, 1.59),
    (3.243, 3.839, 1.548),
    (-1.841, 4.35, 1.49),
    (1.841, 3.839, 1.548),
    (-3.243, 12.972, 1.59),  # 10
    (3.243, 3.839, 1.548),
    (-1.841, 4.35, 1.49),
    (1.841, 3.839, 1.548),
    (-3.243, 12.972, 1.59),
    (3.243, 3.839, 1.548),  # 15
    (-1.841, 2.175, 1.49),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5701200A/first-alternative")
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
