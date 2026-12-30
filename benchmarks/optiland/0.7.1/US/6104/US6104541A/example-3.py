"""Collimator for a laser scanner, 15.7 mm, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.52, 3.23, 1.717),  # 1
    (-39.61, 0.97, None),
    (-13.31, 5.0, 1.78472),
    (36.21, 5.0, 1.713),
    (-16.14, 3.33, None),  # 5
    (14.17, 3.78, 1.713),
    (-189.93, 3.64, None),
    (-27.29, 3.24, 1.78472),
    (INF, 5.327865, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6104541A/example-3")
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
out["ratio_5"] = None  # this program cannot calculate it
print(json.dumps(out))
