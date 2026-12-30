"""Projection lens, 10 elements, 1 mm, f/1. Optiland 0.7.1.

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
    (0.7173, 0.0241, 1.7153),  # 1
    (0.4152, 0.0819, 1.497),
    (3.3813, 0.0011, None),
    (0.3881, 0.0766, 1.6985),
    (1.6749, 0.2108, None),  # 5
    (-17.3998, 0.0149, 1.49),
    (0.1875, 0.0932, None),
    (0.248, 0.0353, 1.711),
    (0.8995, 0.0174, None),
    (1.2516, 0.013, 1.7486),  # 10
    (0.2376, 0.0962, None),
    (-0.2148, 0.0167, 1.6156),
    (0.3189, 0.0835, 1.6204),
    (-0.3962, 0.0011, None),
    (1.4757, 0.0663, 1.497),  # 15
    (-0.359, 0.0766, None),
    (0.5152, 0.0431, 1.56),
    (14.8678, 0.1448, None),
    (INF, 0.223, 1.5163),
    (INF, -0.000213, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038078A/table-5")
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
