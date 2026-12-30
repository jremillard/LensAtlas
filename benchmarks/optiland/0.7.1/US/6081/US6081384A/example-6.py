"""Reading lens for a color scanner, 8 elements, 68.74 mm. Optiland 0.7.1.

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
DISTANCE = 140.849  # of the object

ROWS = [  # radius, thickness, index
    (1000.0, 2.0, 1.54608),  # 1
    (62.93, 2.0, None),
    (40.0, 1.5, 1.51818),
    (13.9, 2.69, None),
    (29.23, 6.0, 1.71615),  # 5
    (2297.58, 9.72, None),
    (79.33, 2.01, 1.6254),
    (17.31, 7.55, 1.49845),
    (-17.31, 2.75, None),
    (23.51, 3.46, 1.61672),  # 10
    (17.45, 3.0, None),
    (-17.57, 1.36, 1.512),
    (28.08, 3.5, 1.57098),
    (-32.94, 111.7434, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081384A/example-6")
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
