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
    (1.496, 0.172, 1.697),  # 1
    (6.176, 0.004, None),
    (1.284, 0.132, 1.62041),
    (0.568, 0.235, None),
    (-2.977, 0.054, 1.48749),  # 5
    (0.648, 0.144, None),
    (0.682, 0.075, 1.84666),
    (0.899, 0.662, None),
    (1.456, 0.079, 1.834),
    (-22.228, 0.487, None),  # 10
    (257.377, 0.179, 1.6968),
    (-0.454, 0.084, 1.84666),
    (-1.151, 0.071, None),
    (-1.891, 0.051, 1.68893),
    (9.092, 0.222, None),  # 15
    (-63.796, 0.063, 1.80518),
    (1.826, 0.173, None),
    (26.692, 0.121, 1.72916),
    (-1.993, 0.004, None),
    (2.096, 0.199, 1.7847),  # 20
    (-2.973, 0.147, None),
    (INF, 0.971, 1.51633),
    (INF, 0.4344382, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805350A/embodiment-4")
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
