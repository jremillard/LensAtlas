"""Reproduction lens, 6 elements, 1 mm, f/3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.05  # no value depends on it
DISTANCE = 23.8345  # of the object

ROWS = [  # radius, thickness, index
    (0.48399, 0.0783, 1.66755),  # 1
    (-2.63178, 0.0456, None),
    (-0.70558, 0.0361, 1.69895),
    (0.53163, 0.111, None),
    (-1.14783, 0.1254, 1.7725),  # 5
    (-0.52277, 0.0053, None),
    (1.18547, 0.1502, 1.7725),
    (-0.59792, 0.0494, 1.62004),
    (-11.56119, 0.138, None),
    (2.64809, 0.0494, 1.57501),  # 10
    (0.7028, 0.552508, None),
    (INF, 0.1162, 1.51633),
    (INF, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4464024A/example-2")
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
