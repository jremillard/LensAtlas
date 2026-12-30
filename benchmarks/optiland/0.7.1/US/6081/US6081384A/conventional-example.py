"""Reading lens for a color scanner, 7 elements, 69.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 146.971  # of the object

ROWS = [  # radius, thickness, index
    (40.29, 3.2, 1.51818),  # 1
    (13.4, 2.18, None),
    (26.61, 6.0, 1.71615),
    (79.12, 11.3, None),
    (68.38, 2.01, 1.6254),  # 5
    (17.36, 7.55, 1.49845),
    (-17.36, 3.5, None),
    (29.5, 3.44, 1.61672),
    (20.54, 5.12, None),
    (-17.25, 1.36, 1.55098),  # 10
    (57.85, 3.3, 1.74794),
    (-38.1, 104.0805, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081384A/conventional-example")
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
