"""Converter lens, 9 elements, -102.03 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (174.802, 2.35, 1.80809),  # 1
    (-85.576, 4.35, None),
    (-71.639, 1.2, 1.90043),
    (15.694, 10.0, 1.673),
    (-29.375, 1.2, 1.8515),  # 5
    (36.929, 0.2, None),
    (31.316, 5.07, 1.738),
    (-149.258, 4.46, None),
    (-65.254, 1.5, 1.90043),
    (32.26, 11.79, 1.673),  # 10
    (-29.549, 1.6, 2.001),
    (-367.485, 1.95, None),
    (-317.571, 11.11, 1.54814),
    (-26.17, -190.14372, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11428910B2/example-4")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
