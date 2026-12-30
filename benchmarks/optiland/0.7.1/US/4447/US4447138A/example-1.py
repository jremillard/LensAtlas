"""Optical disc lens or collimator, 4 elements, 4.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

ROWS = [  # radius, thickness, index
    (10.06, 1.3, 1.74411),  # 1
    (110.131, 0.1, None),
    (6.331, 1.7, 1.74411),
    (16.52, 0.51, None),
    (-4.726, 2.0, 1.74411),  # 5
    (-5.197, 0.1, None),
    (4.352, 1.1, 1.74411),
    (24.402, 1.4, None),
    (INF, 1.2, 1.49),
    (INF, -0.001825, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4447138A/example-1")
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
