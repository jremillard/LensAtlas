"""Telecentric copying lens, 7 elements, magnification -1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 127.39  # of the object

ROWS = [  # radius, thickness, index
    (352.25, 6.3, 1.603),  # 1
    (-116.5, 0.6, None),
    (45.87, 14.7, 1.62),
    (545.0, 21.1, None),
    (-68.9, 6.3, 1.616),  # 5
    (33.95, 29.3, None),
    (72.0, 8.0, 1.486),
    (-72.0, 29.3, None),
    (-33.95, 6.3, 1.616),
    (68.9, 21.1, None),  # 10
    (-545.0, 14.7, 1.62),
    (-45.87, 0.6, None),
    (116.5, 6.3, 1.603),
    (-352.25, 127.239, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4929066A/embodiment-1")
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
