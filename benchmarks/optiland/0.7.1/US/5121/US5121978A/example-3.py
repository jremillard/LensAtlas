"""Telephoto lens, 12 elements, 300.01 mm, f/4.5. Optiland 0.7.1.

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
    (110.73, 9.77, 1.497),  # 1
    (-510.269, 0.3, None),
    (57.369, 12.57, 1.43387),
    (1394.565, 1.18, None),
    (10136.539, 3.7, 1.834),  # 5
    (115.744, 37.37, None),
    (168.672, 5.54, 1.80518),
    (-89.513, 2.8, 1.72),
    (45.421, 4.12, None),
    (2561.735, 2.2, 1.7725),  # 10
    (109.647, 4.0, None),
    (88.666, 6.3, 1.618),
    (-147.726, 0.1, None),
    (46.879, 8.31, 1.51454),
    (-103.724, 2.2, 1.80518),  # 15
    (202.199, 7.64, None),
    (-4599.857, 3.4, 1.58144),
    (-78.37, 6.8, None),
    (-71.385, 2.1, 1.7725),
    (55.106, 24.2, None),  # 20
    (67.323, 3.5, 1.6727),
    (215.688, 82.855204, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5121978A/example-3")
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
