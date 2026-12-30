"""Eyepiece, 6 elements, 18.04 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.9  # no value depends on it

ASPHERES = {  # surface: K
    1: (-9.885652,),
    2: (-1.716466,),
    3: (-1.540226,),
    4: (-13.74345,),
    5: (5.999989,),
    6: (-1.486587,),
    7: (0.388889,),
    8: (14.29674,),
    9: (5.449177,),
    10: (-10.36531,),
    11: (-1.998219,),
    12: (0.3190421,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (34.59, 7.054619, 1.743306),  # 1
    (-18.29531, 4.630236, None),
    (-4.616121, 2.774167, 1.6355),
    (-16.25889, 0.09994897, None),
    (-69.67647, 5.616324, 1.6779),  # 5
    (-16.56895, 0.09991853, None),
    (18.04335, 7.868655, 1.743306),
    (-62.99835, 0.318712, None),
    (39.88752, 2.149302, 1.6355),
    (20.19475, 0.09999348, None),  # 10
    (14.84772, 2.805663, 1.534984),
    (15.05697, 4.872395, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12332501B2/embodiment-5")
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
