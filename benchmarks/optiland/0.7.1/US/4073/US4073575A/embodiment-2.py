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
DISTANCE = 38.956  # of the object

ROWS = [  # radius, thickness, index
    (1.1516, 0.1648, 1.69827),  # 1
    (0.8888, 0.1648, None),
    (1.2917, 0.4193, 1.52564),
    (-3.1101, 0.1648, None),
    (-1.2055, 0.1502, 1.69827),  # 5
    (129.5733, 0.022, None),
    (9.9354, 0.445, 1.49549),
    (-1.1665, 0.5127, None),
    (0.9092, 0.3113, 1.49549),
    (2.1511, 0.1135, None),  # 10
    (0.4547, 0.2985, 1.52564),
    (1.1978, 0.273, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4073575A/embodiment-2")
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
