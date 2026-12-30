"""Telephoto lens, 7 elements, 100 mm, f/4. Optiland 0.7.1.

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
    (32.606, 3.63, 1.80499),  # 1
    (44.872, 0.06, None),
    (28.543, 4.84, 1.80499),
    (32.756, 1.53, None),
    (84.203, 1.62, 1.6918),  # 5
    (23.258, 1.98, None),
    (45.6, 4.05, 1.805),
    (143.79, 10.39, None),
    (-80.291, 2.59, 1.80502),
    (-79.457, 0.7, None),  # 10
    (-46.565, 1.7, 1.59954),
    (207.691, 0.0, None),
    (207.691, 5.58, 1.80508),
    (-47.623, 74.957838, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5548447A/table-iv")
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
