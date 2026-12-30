"""Relay of a projector with a curved mirror, 1:1, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 0.76  # of the object

ROWS = [  # radius, thickness, index
    (INF, 3.0, 1.489144),  # 1
    (INF, 29.64, None),
    (INF, 19.0, 1.489144),
    (-111.67618, 3.53, None),
    (237.40174, 22.53, 1.489144),  # 5
    (-131.61016, 25.35, None),
    (124.28582, 20.0, 1.624081),
    (96.40134, 41.66, None),
    (-161.74108, -41.66, "mirror"),
    (96.40134, -20.0, 1.624081),  # 10
    (124.28582, -25.35, None),
    (-131.61016, -22.53, 1.489144),
    (237.40174, -3.53, None),
    (-111.67618, -19.0, 1.489144),
    (INF, -29.64, None),  # 15
    (INF, -3.0, 1.489144),
    (INF, -0.76, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6896374B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
