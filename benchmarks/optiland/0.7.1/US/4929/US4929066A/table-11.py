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
DISTANCE = 118.38  # of the object

ROWS = [  # radius, thickness, index
    (455.3, 6.8, 1.694),  # 1
    (-144.0, 0.6, None),
    (58.45, 12.3, 1.694),
    (-144.0, 3.8, 1.651),
    (2100.0, 22.4, None),  # 5
    (-77.75, 1.8, 1.613),
    (18.45, 5.0, 1.62),
    (41.0, 30.8, None),
    (98.45, 8.6, 1.62),
    (-98.45, 30.8, None),  # 10
    (-41.0, 5.0, 1.62),
    (-18.45, 1.8, 1.613),
    (77.75, 22.4, None),
    (-2100.0, 3.8, 1.651),
    (144.0, 12.3, 1.694),  # 15
    (-58.4, 0.6, None),
    (144.0, 6.8, 1.694),
    (-455.3, 118.02, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4929066A/table-11")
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
