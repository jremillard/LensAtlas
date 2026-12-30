"""Projection lens, 14 elements, 16 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (58.661, 2.75, 1.72342),  # 1
    (296.068, 0.2, None),
    (38.678, 1.2, 1.84666),
    (12.051, 5.09, None),
    (1635.078, 1.2, 1.7725),  # 5
    (26.158, 9.6, None),
    (-431.762, 1.79, 1.7725),
    (39.186, 2.51, None),
    (-900.519, 3.72, 1.80518),
    (-28.864, 1.98, None),  # 10
    (96.704, 3.11, 1.56883),
    (-142.199, 3.11, None),
    (-29.783, 3.56, 1.48749),
    (-19.289, 22.44, None),
    (-187.062, 3.37, 1.48749),  # 15
    (-23.585, 2.83, None),
    (-19.399, 1.2, 1.697),
    (20.275, 5.86, 1.48749),
    (-32.409, 4.37, None),
    (42.016, 6.03, 1.497),  # 20
    (-27.058, 0.2, None),
    (42.061, 1.2, 1.834),
    (15.654, 6.98, 1.48749),
    (-1138.053, 34.0, None),
    (-100.0, 3.0, 1.7725),  # 25
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.622714, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-10")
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
