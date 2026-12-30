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
    (2.188, 0.115, 1.65844),  # 1
    (41.539, 0.006, None),
    (1.08, 0.125, 1.48749),
    (0.531, 0.182, None),
    (-2.253, 0.05, 1.48749),  # 5
    (0.548, 0.079, None),
    (0.6, 0.116, 1.84666),
    (0.818, 0.537, None),
    (1.306, 0.076, 1.84666),
    (0.451, 0.132, 1.702),  # 10
    (-1.655, 0.509, None),
    (6.247, 0.075, 1.72916),
    (-1.135, 0.059, None),
    (-2.577, 0.047, 1.58144),
    (0.866, 0.084, None),  # 15
    (2.467, 0.059, 1.80518),
    (1.486, 0.301, None),
    (3.214, 0.107, 1.72916),
    (-4.627, 0.006, None),
    (2.096, 0.174, 1.62041),  # 20
    (-2.531, 0.138, None),
    (INF, 0.912, 1.51633),
    (INF, 0.259832, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805350A/embodiment-1")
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
