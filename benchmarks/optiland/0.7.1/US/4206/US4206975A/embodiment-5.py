"""Reproduction lens, 6 elements, 1 mm, f/2.8. Optiland 0.7.1.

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
DISTANCE = 8.942211  # of the object

ROWS = [  # radius, thickness, index
    (3.2586, 0.1701, 1.51633),  # 1
    (0.8763, 0.4454, None),
    (0.7429, 0.2531, 1.72),
    (-3.5722, 0.1458, None),
    (-0.4965, 0.0537, 1.74077),  # 5
    (1.7323, 0.0287, None),
    (-3.3017, 0.1539, 1.755),
    (-0.5374, 0.0328, None),
    (5.6263, 0.1144, 1.755),
    (-1.3686, 0.0775, None),  # 10
    (1.6475, 0.0871, 1.53172),
    (1.1006, 0.9315, None),
    (INF, 0.0426, 1.51633),
    (INF, -0.00013, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4206975A/embodiment-5")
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
