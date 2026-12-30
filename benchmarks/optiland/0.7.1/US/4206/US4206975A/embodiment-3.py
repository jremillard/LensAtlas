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
DISTANCE = 8.932737  # of the object

ROWS = [  # radius, thickness, index
    (1.8926, 0.1693, 1.51633),  # 1
    (0.7632, 0.4423, None),
    (0.742, 0.2531, 1.72),
    (-3.7573, 0.1484, None),
    (-0.4938, 0.0537, 1.74077),  # 5
    (1.7639, 0.0288, None),
    (-3.1687, 0.1399, 1.755),
    (-0.5128, 0.033, None),
    (9.9423, 0.1146, 1.755),
    (-1.4353, 0.0775, None),  # 10
    (2.3422, 0.0855, 1.53172),
    (1.7397, 0.8968, None),
    (INF, 0.0425, 1.51633),
    (INF, 0.000127, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4206975A/embodiment-3")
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
