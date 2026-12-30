"""Tele extender behind the lens, 9 elements, 1.94 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -48.99  # of the object

ROWS = [  # radius, thickness, index
    (45.93, 1.6, 1.883),  # 1
    (23.101, 1.89, None),
    (35.791, 7.75, 1.60342),
    (-46.003, 2.3, None),
    (-57.853, 1.2, 1.7725),  # 5
    (44.676, 8.2, 1.69895),
    (-18.887, 1.2, 1.883),
    (64.81, 6.05, None),
    (59.425, 5.0, 1.65412),
    (-86.355, 2.0, 1.84666),  # 10
    (95.171, 3.62, None),
    (-205.306, 6.09, 1.65412),
    (-25.723, 0.2, None),
    (-77.301, 1.55, 1.84666),
    (-553.877, 58.75834, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8027097B2/example-2")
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
out["m"] = magnification(lens)
print(json.dumps(out))
