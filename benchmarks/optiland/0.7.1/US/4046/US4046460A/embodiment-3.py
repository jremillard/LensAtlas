"""Optical disc lens or collimator, 5 elements, 1 mm. Optiland 0.7.1.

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
DISTANCE = 38.545  # of the object

ROWS = [  # radius, thickness, index
    (2.0768, 0.4352, 1.46654),  # 1
    (-1.5056, 0.1394, None),
    (-1.1772, 0.1399, 1.69827),
    (43.5465, 0.0567, None),
    (1.6841, 0.4969, 1.46654),  # 5
    (-3.6017, 0.6995, None),
    (0.8045, 0.3576, 1.46654),
    (2.6438, 0.0198, None),
    (0.3845, 0.2663, 1.52564),
    (0.943, 0.2164, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4046460A/embodiment-3")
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
