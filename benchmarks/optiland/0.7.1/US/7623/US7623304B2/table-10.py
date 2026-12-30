"""Projection lens, 13 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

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
    (24.122, 1.2, 1.84666),  # 1
    (14.045, 5.09, None),
    (87.269, 3.74, 1.6727),
    (-55.482, 0.2, None),
    (147.328, 1.2, 1.8042),  # 5
    (14.505, 3.49, None),
    (-94.574, 1.2, 1.713),
    (36.438, 6.49, None),
    (-644.843, 4.55, 1.6968),
    (-30.797, 2.74, None),  # 10
    (-16.965, 3.58, 1.48749),
    (-15.216, 0.2, None),
    (49.708, 3.24, 1.80518),
    (996.819, 23.2, None),
    (-71.67, 2.2, 1.834),  # 15
    (21.186, 4.82, 1.48749),
    (-37.944, 8.52, None),
    (37.949, 5.54, 1.5168),
    (-35.101, 0.2, None),
    (46.301, 1.2, 1.834),  # 20
    (16.657, 7.04, 1.48749),
    (-93.805, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.6334067, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-10")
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
