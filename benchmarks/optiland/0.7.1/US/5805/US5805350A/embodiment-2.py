"""Wide-angle zoom lens for projection television, wide-angle end, 11 elements, f/2.53. Optiland 0.7.1.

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
    (1.488, 0.188, 1.65844),  # 1
    (12.189, 0.039, None),
    (1.513, 0.109, 1.62041),
    (0.596, 0.19, None),
    (-3.311, 0.05, 1.51454),  # 5
    (0.581, 0.101, None),
    (0.661, 0.151, 1.84666),
    (0.957, 0.497, None),
    (1.317, 0.121, 1.84666),
    (4.036, 0.214, None),  # 10
    (4.825, 0.199, 1.741),
    (-0.447, 0.078, 1.84666),
    (-1.275, 0.08, None),
    (-2.313, 0.047, 1.48749),
    (4.028, 0.332, None),  # 15
    (8.383, 0.059, 1.80518),
    (1.306, 0.194, None),
    (9.368, 0.112, 1.713),
    (-2.214, 0.004, None),
    (1.801, 0.206, 1.72342),  # 20
    (-2.544, 0.137, None),
    (INF, 0.899, 1.51633),
    (INF, 0.4494031, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805350A/embodiment-2")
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
