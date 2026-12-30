"""Endoscope objective, 6 elements, 0.794 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.04  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0886, 1.51633),  # 1
    (0.3932, 0.1329, None),
    (3.4298, 0.0665, 1.51633),
    (0.4338, 0.4209, 1.883),
    (-7.9322, 0.0066, None),  # 5
    (INF, 0.0886, 1.883),
    (INF, 0.0576, None),
    (INF, 0.0886, 1.51633),
    (INF, 0.0443, None),
    (-2.185, 0.0665, 1.78472),  # 10
    (0.5047, 0.3434, 1.6968),
    (-0.8824, 0.2437, None),
    (1.163, 0.926, 1.72916),
    (INF, 0.1772, 1.54814),
    (INF, 0.3545, 1.514),  # 15
    (INF, 0.1661, 1.497),
    (INF, 0.041, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6206825B1/embodiment-2")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
