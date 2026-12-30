"""Eyepiece, 6 elements, 17.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K
    1: (-7.231918,),
    2: (-1.701368,),
    3: (-1.542666,),
    4: (-13.32712,),
    5: (6.513956,),
    6: (-1.563014,),
    7: (0.4344087,),
    8: (19.6337,),
    9: (3.7448,),
    10: (-2.896659,),
    11: (-1.423038,),
    12: (0.2340736,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (32.4305, 6.533362, 1.774002),  # 1
    (-17.36203, 3.247612, None),
    (-5.269202, 2.197733, 1.761822),
    (-16.77116, 0.3460343, None),
    (-59.18699, 4.981971, 1.740999),  # 5
    (-15.00258, 0.1000001, None),
    (17.76288, 6.939857, 1.802793),
    (-97.6503, 0.4864206, None),
    (40.38309, 1.999998, 1.6355),
    (11.8288, 0.8972701, None),  # 10
    (13.50463, 2.726281, 1.589128),
    (12.86075, 4.563863, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12332501B2/embodiment-2")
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
