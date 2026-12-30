"""Telecentric copying lens, 11 elements, magnification -1. Optiland 0.7.1.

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
DISTANCE = 111.37  # of the object

ROWS = [  # radius, thickness, index
    (457.4, 3.5, 1.648),  # 1
    (120.0, 12.5, 1.694),
    (-144.7, 0.5, None),
    (59.35, 16.0, 1.694),
    (1850.0, 22.65, None),  # 5
    (-78.75, 5.0, 1.62),
    (-30.2, 1.8, 1.595),
    (41.15, 30.8, None),
    (98.9, 8.6, 1.62),
    (-98.9, 30.7, None),  # 10
    (-42.1, 5.0, 1.62),
    (-19.0, 1.8, 1.613),
    (82.6, 22.65, None),
    (INF, 16.0, 1.694),
    (-60.55, 0.5, None),  # 15
    (144.7, 12.5, 1.694),
    (-120.0, 3.5, 1.651),
    (-457.4, 111.813, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4929066A/embodiment-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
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
out["magnification"] = magnification(lens)
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
