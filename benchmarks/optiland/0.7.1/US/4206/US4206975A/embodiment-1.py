"""Reproduction lens, 6 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 0.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.3173, 1.52287),  # 1
    (INF, 8.7347, None),
    (2.4516, 0.1695, 1.51633),
    (0.8349, 0.4442, None),
    (0.7325, 0.253, 1.72),  # 5
    (-3.7637, 0.1461, None),
    (-0.4965, 0.0534, 1.74077),
    (1.6977, 0.0284, None),
    (-3.1462, 0.1536, 1.755),
    (-0.5251, 0.0326, None),  # 10
    (4.7802, 0.1144, 1.755),
    (-1.5031, 0.0776, None),
    (1.9016, 0.0868, 1.53172),
    (1.2542, 0.8849, None),
    (INF, 0.0668, 1.51633),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4206975A/embodiment-1")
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
