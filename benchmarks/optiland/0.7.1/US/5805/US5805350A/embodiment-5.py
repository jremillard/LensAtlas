"""Wide-angle zoom lens for projection television, wide-angle end, 11 elements, f/2.54. Optiland 0.7.1.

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
    (1.428, 0.056, 1.65844),  # 1
    (0.564, 0.19, None),
    (-5.176, 0.048, 1.48749),
    (1.031, 0.03, None),
    (0.808, 0.09, 1.80518),  # 5
    (1.432, 0.471, None),
    (1.282, 0.104, 1.6968),
    (-2.478, 0.412, None),
    (4.844, 0.137, 1.63854),
    (-0.5, 0.052, 1.76182),  # 10
    (-1.758, 0.148, None),
    (-1.02, 0.044, 1.51742),
    (0.724, 0.093, 1.71736),
    (1.233, 0.284, None),
    (INF, 0.06, 1.80518),  # 15
    (2.094, 0.054, None),
    (14.234, 0.171, 1.62041),
    (-1.14, 0.004, None),
    (1.632, 0.229, 1.65844),
    (-2.729, 0.14, None),  # 20
    (INF, 0.919, 1.51633),
    (INF, 0.3748144, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805350A/embodiment-5")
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
