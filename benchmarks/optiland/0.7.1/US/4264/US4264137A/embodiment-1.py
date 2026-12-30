"""Camera lens, 8 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.60845, 0.1865, 1.56873),  # 1
    (4.18103, 0.0056, None),
    (0.96881, 0.0699, 1.691),
    (0.42106, 0.1865, None),
    (1.21657, 0.0699, 1.691),  # 5
    (0.43682, 0.1259, None),
    (1.69992, 0.1072, 1.80518),
    (4.66243, 0.0056, None),
    (1.6167, 0.5129, 1.59551),
    (-0.70561, 0.0769, None),  # 10
    (-1.11446, 0.2191, 1.84666),
    (2.97617, 0.0326, None),
    (-2.11409, 0.0932, 1.617),
    (-0.66761, 0.0056, None),
    (-9.75334, 0.0932, 1.617),  # 15
    (-0.98634, 1.737414, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4264137A/embodiment-1")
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
