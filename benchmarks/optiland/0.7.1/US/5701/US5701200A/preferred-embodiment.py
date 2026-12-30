"""Solid plastic relay for endoscopes, polycarbonate and acrylic, F/7.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.2  # no value depends on it
DISTANCE = 3.4  # of the object
OBJECT_INDEX = 1.49

ASPHERES = {  # surface: K
    1: (-1.061,),
    2: (-2.405,),
    3: (-2.405,),
    4: (-1.061,),
    5: (-1.061,),
    6: (-2.405,),
    7: (-2.405,),
    8: (-1.061,),
    9: (-1.061,),
    10: (-2.405,),
    11: (-2.405,),
    12: (-1.061,),
    13: (-1.061,),
    14: (-2.405,),
    15: (-2.405,),
    16: (-1.061,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.02, 4.538, 1.548),  # 1
    (-3.798, 8.477, 1.585),
    (3.798, 4.538, 1.548),
    (-2.02, 6.8, 1.49),
    (2.02, 4.538, 1.548),  # 5
    (-3.798, 8.477, 1.585),
    (3.798, 4.538, 1.548),
    (-2.02, 6.8, 1.49),
    (2.02, 4.538, 1.548),
    (-3.798, 8.477, 1.585),  # 10
    (3.798, 4.538, 1.548),
    (-2.02, 6.8, 1.49),
    (2.02, 4.538, 1.548),
    (-3.798, 8.477, 1.585),
    (3.798, 4.538, 1.548),  # 15
    (-2.02, 3.4, 1.49),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5701200A/preferred-embodiment")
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
