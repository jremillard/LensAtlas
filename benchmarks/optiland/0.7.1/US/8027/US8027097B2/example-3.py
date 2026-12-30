"""Tele extender behind the lens, 9 elements, 1.93 times. Optiland 0.7.1.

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
    (49.83, 1.6, 1.883),  # 1
    (23.185, 1.85, None),
    (35.557, 7.05, 1.65412),
    (-46.498, 1.92, None),
    (-59.005, 1.2, 1.7725),  # 5
    (43.373, 8.2, 1.69895),
    (-19.332, 1.2, 1.883),
    (67.563, 8.01, None),
    (71.755, 5.0, 1.62588),
    (-67.36, 2.0, 1.84666),  # 10
    (132.602, 2.14, None),
    (-164.863, 6.09, 1.65412),
    (-25.521, 0.2, None),
    (-71.715, 1.55, 1.84666),
    (-403.337, 59.39575, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8027097B2/example-3")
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
