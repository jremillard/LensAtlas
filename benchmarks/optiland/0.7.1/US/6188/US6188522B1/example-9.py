"""Projection lens, 9 elements, 28.1 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (23.015, 1.7, 1.51454),  # 1
    (11.087, 4.0, None),
    (57.851, 4.0, 1.7725),
    (-79.932, 1.2, None),
    (-37.82, 2.0, 1.497),  # 5
    (12.676, 5.6, 1.50137),
    (-55.012, 1.3, None),
    (204.097, 4.0, 1.7495),
    (-68.864, 1.5, 1.76182),
    (82.4, 1.0, None),  # 10
    (-143.783, 3.0, 1.7945),
    (-15.036, 1.0, None),
    (-11.978, 1.5, 1.69895),
    (48.703, 0.4, None),
    (103.806, 2.8, 1.7945),  # 15
    (-15.511, 33.6381, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6188522B1/example-9")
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
