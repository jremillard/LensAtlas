"""Eyepiece, 6 elements, 18.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K
    1: (-5.588363,),
    2: (-1.630976,),
    3: (-1.475402,),
    4: (-18.12652,),
    5: (5.858847,),
    6: (-1.556961,),
    7: (0.4642134,),
    8: (-283.9893,),
    9: (4.960968,),
    10: (-3.602109,),
    11: (-1.508776,),
    12: (0.2016295,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.87253, 6.460155, 1.774002),  # 1
    (-22.85204, 3.129491, None),
    (-6.22714, 2.264785, 1.761822),
    (-20.218, 0.9231806, None),
    (-57.02859, 5.156383, 1.740999),  # 5
    (-13.29786, 0.09999844, None),
    (18.22608, 6.305331, 1.774002),
    (-428.7882, 0.5136817, None),
    (46.02049, 1.999998, 1.6355),
    (10.85231, 0.4075988, None),  # 10
    (12.90032, 2.578722, 1.568883),
    (12.25513, 5.031843, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12332501B2/embodiment-3")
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
