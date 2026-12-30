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
DISTANCE = 38.401  # of the object

ROWS = [  # radius, thickness, index
    (2.5437, 0.4119, 1.46654),  # 1
    (-1.4293, 0.1349, None),
    (-1.1468, 0.1439, 1.69827),
    (-101.4317, 0.0547, None),
    (2.1904, 0.3958, 1.46654),  # 5
    (-2.7085, 1.0741, None),
    (0.7936, 0.2698, 1.46654),
    (6.0349, 0.027, None),
    (0.3806, 0.2788, 1.52564),
    (0.7966, 0.219, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4046460A/embodiment-2")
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
