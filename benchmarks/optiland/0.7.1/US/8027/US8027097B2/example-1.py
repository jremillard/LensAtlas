"""Tele extender behind the lens, 9 elements, 1.95 times. Optiland 0.7.1.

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
    (45.838, 1.6, 1.883),  # 1
    (23.277, 1.8, None),
    (35.275, 7.21, 1.60342),
    (-47.454, 2.61, None),
    (-56.981, 1.2, 1.7725),  # 5
    (44.889, 8.2, 1.69895),
    (-19.036, 1.2, 1.883),
    (58.668, 4.77, None),
    (57.612, 5.0, 1.6134),
    (-120.184, 2.0, 1.84666),  # 10
    (111.953, 5.21, None),
    (-155.434, 6.09, 1.6134),
    (-25.349, 0.2, None),
    (-87.97, 1.55, 1.84666),
    (-457.285, 58.72673, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8027097B2/example-1")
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
