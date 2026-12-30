"""Optical disc lens or collimator, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4416  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 39.04  # of the object

ROWS = [  # radius, thickness, index
    (1.1559, 0.1648, 1.69827),  # 1
    (0.889, 0.163, None),
    (1.2571, 0.4084, 1.52564),
    (-3.391, 0.1648, None),
    (-1.2088, 0.1575, 1.69827),  # 5
    (INF, 0.0238, None),
    (12.511, 0.4524, 1.49549),
    (-1.1727, 0.4286, None),
    (0.9474, 0.3425, 1.49549),
    (3.0668, 0.1465, None),  # 10
    (0.4277, 0.2821, 1.46654),
    (1.1172, 0.274, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4073575A/embodiment-1")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
