"""Zoom lens, 11 elements, 5.212 to 37 mm, f/2.8 to 3.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d12, d14, d21
    1: (1.0, 30.1, 2.0, 4.68, 17.625928),
    2: (24.11, 10.06, 3.0, 3.75, 21.098919),
    3: (39.32, 1.0, 4.0, 2.87, 22.826611),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.19678e-05, -6.54588e-08, 2.08452e-09, -2.6828e-11),
    18: (0.0, 5.42704e-05, 4.1634e-07, -7.58263e-09, 5.76592e-11),
}  # fmt: skip


def rows(d5, d11, d12, d14, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (184.868, 2.77, 1.80518),  # 1
        (53.603, 9.64, 1.60311),
        (-220.552, 0.1, None),
        (45.836, 5.46, 1.79952),
        (114.863, d5, None),  # 5
        (107.869, 1.0, 1.7725),
        (9.487, 6.2, None),
        (-63.336, 1.01, 1.816),
        (18.195, 0.1, None),
        (15.698, 3.9, 1.84666),  # 10
        (245.211, d11, None),
        (INF, d12, None),
        (-9.085, 1.0, 1.7725),
        (-14.115, d14, None),
        (18.568, 2.0, 1.80518),  # 15
        (20.922, 0.51, None),
        (32.738, 3.5, 1.63854),
        (-22.043, 2.5, None),
        (26.672, 1.0, 1.84666),
        (10.566, 9.28, 1.60311),  # 20
        (-28.506, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229962B1/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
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
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
