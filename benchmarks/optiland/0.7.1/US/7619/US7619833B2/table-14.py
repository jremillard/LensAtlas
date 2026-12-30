"""Projection lens, 13 elements, 15.5 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.78  # no value depends on it

ROWS = [  # radius, thickness, index
    (84.018, 2.5, 1.6968),  # 1
    (715.149, 0.2, None),
    (30.539, 1.2, 1.84666),
    (11.751, 5.41, None),
    (-938.583, 1.2, 1.62041),  # 5
    (24.27, 9.94, None),
    (206.317, 1.2, 1.7725),
    (34.447, 2.06, None),
    (184.473, 4.01, 1.80518),
    (-30.266, 0.2, None),  # 10
    (-2130.369, 1.97, 1.80518),
    (-202.442, 5.88, None),
    (-23.79, 3.41, 1.48749),
    (-17.246, 16.29, None),
    (114.738, 3.91, 1.48749),  # 15
    (-20.831, 1.0, None),
    (-19.543, 1.2, 1.697),
    (18.384, 5.19, 1.48749),
    (-47.835, 7.56, None),
    (41.868, 5.88, 1.497),  # 20
    (-28.528, 0.2, None),
    (48.42, 1.2, 1.834),
    (16.235, 7.43, 1.48749),
    (-104.619, 34.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.6220609, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-14")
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
