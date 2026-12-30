"""Ultrafiche reader lens, 7 mm F/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.34  # no value depends on it
DISTANCE = 1135.967  # of the object

ROWS = [  # radius, thickness, index
    (115.6208, 2.286, 1.785),  # 1
    (-301.752, 12.8016, None),
    (19.1008, 1.27, 1.691),
    (8.9154, 34.4678, None),
    (67.93992, 4.064, 1.734),  # 5
    (-13.4112, 0.70866, None),
    (-11.7348, 1.016, 1.805),
    (-39.5986, 0.127, None),
    (18.1229, 6.8834, 1.734),
    (-35.6108, 0.127, None),  # 10
    (9.6012, 2.54, 1.734),
    (85.29066, 0.0508, None),
    (195.6308, 4.7498, 1.805),
    (7.366, 1.3716, None),
    (INF, 3.1496, 1.52),  # 15
    (INF, 0.04046984, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3998528A/table-1")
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
out["enlargement"] = magnification(lens)
print(json.dumps(out))
