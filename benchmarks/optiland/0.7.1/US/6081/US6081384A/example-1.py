"""Reading lens for a color scanner, 8 elements, 68.87 mm. Optiland 0.7.1.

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
DISTANCE = 144.031  # of the object

ROWS = [  # radius, thickness, index
    (INF, 2.0, 1.54608),  # 1
    (91.43, 0.5, None),
    (34.12, 2.8, 1.51818),
    (13.44, 2.12, None),
    (30.9, 7.47, 1.71615),  # 5
    (227.96, 8.66, None),
    (59.63, 2.71, 1.6254),
    (17.25, 7.97, 1.49845),
    (-17.25, 4.44, None),
    (28.88, 2.84, 1.61672),  # 10
    (19.78, 4.54, None),
    (-17.28, 1.11, 1.55099),
    (69.77, 3.3, 1.74794),
    (-37.07, 105.7818, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081384A/example-1")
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
