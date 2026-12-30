"""Projection lens, 13 elements, 16.03 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (45.471, 3.17, 1.6968),  # 1
    (203.309, 0.2, None),
    (37.994, 1.2, 1.80518),
    (11.654, 5.28, None),
    (-420.334, 1.2, 1.62041),  # 5
    (19.939, 9.07, None),
    (86.923, 1.2, 1.8061),
    (31.779, 2.01, None),
    (119.688, 4.5, 1.80518),
    (-26.561, 6.09, None),  # 10
    (-19.081, 4.7, 1.5168),
    (-16.622, 19.02, None),
    (80.583, 4.5, 1.5168),
    (-22.326, 1.6, None),
    (-19.155, 1.2, 1.8042),  # 15
    (20.348, 6.3, 1.5168),
    (-33.804, 3.24, None),
    (46.138, 6.27, 1.497),
    (-24.018, 0.37, None),
    (43.383, 1.2, 1.834),  # 20
    (15.496, 6.77, 1.5168),
    (356.731, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.6193562, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-15")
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
