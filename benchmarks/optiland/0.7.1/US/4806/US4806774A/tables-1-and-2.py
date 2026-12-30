"""Fourier inspection lens for patterned wafers, 10x, 442.5 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 25.4  # of the object

ROWS = [  # radius, thickness, index
    (29.4604, 7.62, 1.788594),  # 1
    (-1550.4129, 0.8196, None),
    (-59.1204, 6.35, 1.788594),
    (-42.6729, 7.3181, None),
    (-25.8759, 3.81, 1.715683),  # 5
    (31.6136, 9.2731, None),
    (395.2013, 12.7, 1.788594),
    (-46.9393, 1.1064, None),
    (76.1677, 12.7, 1.788594),
    (1792.0762, 23.061, None),  # 10
    (INF, 1.5, 1.532617),
    (INF, 12.7, None),
    (44.9835, 12.7, 1.532617),
    (-108.6354, 8.1484, None),
    (-186.5238, 9.525, 1.788594),  # 15
    (56.7478, 47.7058, None),
    (-12.2051, 9.525, 1.574533),
    (-16.9977, 194.7294, None),
    (70.7985, 12.7, 1.466149),
    (88.1911, 291.8083, None),  # 20
    (203.8331, 6.35, 1.526025),
    (INF, 55.9925, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4806774A/tables-1-and-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["f1"] = focal_length(build(ROWS[0:10]))
out["f2"] = focal_length(build(ROWS[12:22]))
print(json.dumps(out))
