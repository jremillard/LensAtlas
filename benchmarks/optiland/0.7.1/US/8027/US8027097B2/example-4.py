"""Tele extender behind the lens, 9 elements, 1.99 times. Optiland 0.7.1.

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
    (55.412, 1.6, 1.883),  # 1
    (23.948, 3.49, None),
    (34.863, 6.24, 1.68893),
    (-54.897, 2.31, None),
    (-77.503, 1.2, 1.7725),  # 5
    (41.658, 8.2, 1.6398),
    (-21.36, 1.2, 1.883),
    (96.03, 2.41, None),
    (68.813, 5.0, 1.57501),
    (-144.939, 2.0, 2.14352),  # 10
    (104.012, 6.02, None),
    (-582.119, 6.09, 1.7495),
    (-27.173, 0.2, None),
    (-59.428, 1.55, 1.834),
    (-738.311, 59.84777, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8027097B2/example-4")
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
