"""Wide-angle zoom lens for projection television, wide-angle end, 11 elements, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.597, 0.229, 1.697),  # 1
    (7.125, 0.01, None),
    (1.347, 0.09, 1.62041),
    (0.595, 0.249, None),
    (-2.995, 0.057, 1.48749),  # 5
    (0.66, 0.164, None),
    (0.701, 0.096, 1.84666),
    (0.919, 0.583, None),
    (1.345, 0.083, 1.834),
    (-105.733, 0.489, None),  # 10
    (20.646, 0.181, 1.6968),
    (-0.446, 0.09, 1.84666),
    (-1.24, 0.07, None),
    (-1.774, 0.054, 1.68893),
    (5.045, 0.179, None),  # 15
    (-22.239, 0.067, 1.80518),
    (2.056, 0.141, None),
    (32.734, 0.136, 1.72916),
    (-1.764, 0.004, None),
    (2.316, 0.219, 1.7847),  # 20
    (-2.476, 0.157, None),
    (INF, 1.032, 1.51633),
    (INF, 0.4193576, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805350A/embodiment-3")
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
