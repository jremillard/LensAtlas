"""Projection lens, 14 elements, 15.97 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (32.106, 1.5, 1.834),  # 1
    (14.894, 4.44, None),
    (95.965, 3.05, 1.80518),
    (-48.411, 0.2, None),
    (-1996.799, 2.01, 1.7725),  # 5
    (13.641, 5.39, None),
    (-21.536, 1.4, 1.80518),
    (18.684, 8.09, 1.72342),
    (-26.697, 0.2, None),
    (251.873, 4.06, 1.80518),  # 10
    (-37.708, 2.92, None),
    (-20.561, 3.5, 1.48749),
    (-17.522, 27.15, None),
    (-172.734, 7.81, 1.48749),
    (-19.778, 1.09, None),  # 15
    (-17.414, 1.0, 1.8061),
    (23.08, 6.02, 1.60342),
    (-32.704, 0.2, None),
    (39.122, 6.31, 1.48749),
    (-25.803, 0.2, None),  # 20
    (43.911, 1.2, 1.834),
    (16.217, 7.23, 1.48749),
    (-169.264, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6309369, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7672065B2/table-5")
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
