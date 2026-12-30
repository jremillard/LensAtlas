"""Telecentric copying lens, 11 elements, magnification -0.8. Optiland 0.7.1.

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
    (98.45, 7.74, 1.62),
    (-78.76, 24.64, None),  # 10
    (-32.8, 4.0, 1.62),
    (-14.76, 1.44, 1.613),
    (62.2, 17.92, None),
    (-1680.0, 3.04, 1.651),
    (115.2, 9.84, 1.694),  # 15
    (-46.76, 0.48, None),
    (115.2, 5.44, 1.694),
    (-364.24, 94.5527, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4929066A/embodiment-10")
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
