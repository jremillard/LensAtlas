"""Projection lens, 14 elements, 16 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (44.518, 3.19, 1.6968),  # 1
    (189.427, 0.2, None),
    (37.132, 1.2, 1.84666),
    (11.533, 5.27, None),
    (-1723.046, 1.2, 1.62041),  # 5
    (22.704, 7.72, None),
    (-501.372, 2.5, 1.7725),
    (42.947, 2.08, None),
    (-767.721, 4.5, 1.80518),
    (-29.817, 0.2, None),  # 10
    (716.065, 3.5, 1.80518),
    (-106.607, 4.31, None),
    (-24.629, 3.54, 1.48749),
    (-17.829, 21.15, None),
    (447.567, 3.73, 1.48749),  # 15
    (-22.012, 1.62, None),
    (-19.72, 1.2, 1.697),
    (20.264, 7.0, 1.48749),
    (-35.256, 4.0, None),
    (40.071, 5.92, 1.497),  # 20
    (-29.004, 0.2, None),
    (41.457, 1.2, 1.834),
    (15.587, 6.85, 1.48749),
    (816.987, 34.0, None),
    (-100.0, 3.0, 1.7725),  # 25
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6236837, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-11")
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
