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
DISTANCE = 8.935004  # of the object

ROWS = [  # radius, thickness, index
    (1.7842, 0.1688, 1.51633),  # 1
    (0.5967, 0.4389, None),
    (0.7535, 0.2534, 1.72),
    (-2.544, 0.1578, None),
    (-0.52, 0.0537, 1.74077),  # 5
    (1.5175, 0.0292, None),
    (-6.0605, 0.1405, 1.755),
    (-0.5356, 0.0335, None),
    (-6.7837, 0.1153, 1.755),
    (-1.239, 0.0798, None),  # 10
    (1.823, 0.0944, 1.7725),
    (1.6576, 1.017313, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4206975A/embodiment-2")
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
