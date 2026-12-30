"""Camera lens, 8 elements, 100 mm, f/4.1. Optiland 0.7.1.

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
    (5781.808, 7.92, 1.51633),  # 1
    (-544.629, 0.354, None),
    (161.965, 4.425, 1.7495),
    (46.863, 22.675, None),
    (-128.013, 3.54, 1.51633),  # 5
    (71.544, 10.776, None),
    (478.029, 12.394, 1.7495),
    (-186.159, 0.531, None),
    (71.24, 20.473, 1.6779),
    (-198.374, 34.557, None),  # 10
    (144.315, 16.298, 1.6968),
    (-33.911, 3.614, 1.834),
    (86.158, 4.571, None),
    (1392.204, 5.931, 1.6968),
    (-67.681, 131.508786, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4660940A/example-1")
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
