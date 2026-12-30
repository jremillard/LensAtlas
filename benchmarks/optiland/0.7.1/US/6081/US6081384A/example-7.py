"""Reading lens for a color scanner, 8 elements, 69.28 mm. Optiland 0.7.1.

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
DISTANCE = 142.813  # of the object

ROWS = [  # radius, thickness, index
    (40.3, 3.2, 1.51818),  # 1
    (13.27, 3.73, None),
    (31.93, 5.39, 1.71615),
    (207.38, 8.27, None),
    (INF, 2.0, 1.54608),  # 5
    (76.14, 0.5, None),
    (52.2, 1.41, 1.6254),
    (17.35, 7.55, 1.49845),
    (-17.35, 2.75, None),
    (19.06, 2.89, 1.51825),  # 10
    (14.34, 4.78, None),
    (-19.98, 1.35, 1.512),
    (16.22, 3.51, 1.57098),
    (-35.77, 109.9903, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081384A/example-7")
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
