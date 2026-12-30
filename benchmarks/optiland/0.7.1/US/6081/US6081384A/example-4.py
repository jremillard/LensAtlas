"""Reading lens for a color scanner, 8 elements, 69.48 mm. Optiland 0.7.1.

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
DISTANCE = 150.648  # of the object

ROWS = [  # radius, thickness, index
    (40.2, 1.5, 1.51818),  # 1
    (13.44, 1.88, None),
    (34.54, 6.0, 1.71615),
    (1034.87, 10.95, None),
    (68.64, 1.41, 1.6254),  # 5
    (17.23, 7.55, 1.49845),
    (-17.23, 3.5, None),
    (24.51, 2.0, 1.61672),
    (17.21, 7.22, None),
    (-18.47, 1.36, 1.55099),  # 10
    (36.97, 3.3, 1.74794),
    (-35.01, 0.3, None),
    (INF, 2.0, 1.54608),
    (95.49, 100.0543, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081384A/example-4")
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
