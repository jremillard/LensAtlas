"""Reproduction lens, 5 elements, 1 mm, f/3.8. Optiland 0.7.1.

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
DISTANCE = 23.8895  # of the object

ROWS = [  # radius, thickness, index
    (0.39115, 0.082, 1.60342),  # 1
    (77.76424, 0.0287, None),
    (-0.76933, 0.0361, 1.72825),
    (0.48654, 0.0584, None),
    (-1.39261, 0.1897, 1.713),  # 5
    (-0.45525, 0.0053, None),
    (0.67584, 0.1444, 1.713),
    (5.72687, 0.1394, None),
    (2.46149, 0.0495, 1.64769),
    (0.59315, 0.58173, None),  # 10
    (INF, 0.1162, 1.51633),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4464024A/example-7")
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
