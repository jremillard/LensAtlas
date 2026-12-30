"""Projection lens, 14 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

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
    (48.494, 2.96, 1.7725),  # 1
    (161.848, 0.2, None),
    (30.909, 1.2, 1.834),
    (11.845, 4.86, None),
    (290.773, 1.2, 1.713),  # 5
    (21.069, 3.94, None),
    (-30.059, 2.14, 1.84666),
    (14.561, 8.7, 1.7552),
    (-29.191, 2.8, None),
    (160.197, 3.72, 1.80518),  # 10
    (-45.177, 4.19, None),
    (-20.693, 3.15, 1.48749),
    (-17.85, 21.12, None),
    (-128.543, 3.15, 1.713),
    (-24.836, 1.22, None),  # 15
    (-19.404, 1.0, 1.8042),
    (22.262, 5.49, 1.48749),
    (-30.362, 5.78, None),
    (63.456, 5.89, 1.48749),
    (-23.572, 0.2, None),  # 20
    (38.093, 1.2, 1.801),
    (17.206, 6.4, 1.48749),
    (-596.424, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6384702, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-16")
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
