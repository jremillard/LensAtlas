"""Infrared zoom relay telescope, 6 elements, 168.5 to 811.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d10, d12, d13
    1: (149.6314, 102.3112, 14.1986, 43.2308, 172.1561),
    2: (112.9792, 93.8276, 27.3304, 75.2094, 172.2072),
    3: (81.5086, 91.059, 31.3436, 105.4862, 172.4667),
    4: (54.7624, 91.3384, 17.6022, 145.6944, 173.3063),
    5: (26.4668, 102.362, 17.018, 163.5252, 172.9984),
}

ASPHERES = {  # surface: K
    1: (-1.0,),
    11: (-1.0,),
}  # fmt: skip


def rows(d6, d8, d10, d12, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (548.902433, 8.580653, 4.003),  # 1
        (1267.095789, 186.483041, None),
        (85.977095, 4.411015, 2.407),
        (73.771684, 149.844582, None),
        (162.943642, 9.385097, 4.003),  # 5
        (274.099249, d6, None),
        (-38.703682, 2.802814, 2.407),
        (-69.892697, d8, None),
        (-288.088426, 7.48919, 4.003),
        (-184.754139, d10, None),  # 10
        (277.067924, 7.586447, 4.003),
        (494.075644, d12, None),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3825315A/table-2a")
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
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = abs(focal_length(lens))
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = abs(focal_length(lens))
print(json.dumps(out))
