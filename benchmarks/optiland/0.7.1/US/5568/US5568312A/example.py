"""Relay of an endoscope with six plastic and glass rods, 1 : 1. Optiland 0.7.1.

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
DISTANCE = 0.5  # of the object

ASPHERES = {  # surface: K
    1: (0.048,),
    2: (0.56,),
    5: (0.56,),
    6: (0.048,),
    7: (0.048,),
    8: (0.56,),
    11: (0.56,),
    12: (0.048,),
    13: (0.048,),
    14: (0.56,),
    17: (0.56,),
    18: (0.048,),
    19: (0.048,),
    20: (0.56,),
    23: (0.56,),
    24: (0.048,),
    25: (0.048,),
    26: (0.56,),
    29: (0.56,),
    30: (0.048,),
    31: (0.048,),
    32: (0.56,),
    35: (0.56,),
    36: (0.048,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.386, 10.257, 1.585),  # 1
    (6.199, 0.936, 1.541),
    (INF, 26.72, 1.517),
    (INF, 0.936, 1.541),
    (-6.199, 10.257, 1.585),  # 5
    (-16.386, 0.5, None),
    (16.386, 10.257, 1.585),
    (6.199, 0.936, 1.541),
    (INF, 26.72, 1.517),
    (INF, 0.936, 1.541),  # 10
    (-6.199, 10.257, 1.585),
    (-16.386, 1.0, None),
    (16.386, 10.257, 1.585),
    (6.199, 0.936, 1.541),
    (INF, 26.72, 1.517),  # 15
    (INF, 0.936, 1.541),
    (-6.199, 10.257, 1.585),
    (-16.386, 0.5, None),
    (16.386, 10.257, 1.585),
    (6.199, 0.936, 1.541),  # 20
    (INF, 26.72, 1.517),
    (INF, 0.936, 1.541),
    (-6.199, 10.257, 1.585),
    (-16.386, 1.0, None),
    (16.386, 10.257, 1.585),  # 25
    (6.199, 0.936, 1.541),
    (INF, 26.72, 1.517),
    (INF, 0.936, 1.541),
    (-6.199, 10.257, 1.585),
    (-16.386, 0.5, None),  # 30
    (16.386, 10.257, 1.585),
    (6.199, 0.936, 1.541),
    (INF, 26.72, 1.517),
    (INF, 0.936, 1.541),
    (-6.199, 10.257, 1.585),  # 35
    (-16.386, 0.1602842, None),  # 36
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5568312A/example")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
