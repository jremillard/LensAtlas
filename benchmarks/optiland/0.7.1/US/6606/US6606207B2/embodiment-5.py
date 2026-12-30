"""Reproduction lens, 6 elements, 38.81 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (14.157, 3.64, 1.6968),  # 1
    (18.619, 0.75, None),
    (-29.043, 1.6, 1.76182),
    (379.622, 0.26, None),
    (INF, 1.0, None),  # 5
    (22.934, 6.27, 1.7725),
    (-20.175, 0.54, None),
    (-11.718, 3.82, 1.74077),
    (-13.902, 6.88, None),
    (-10.644, 1.36, 1.62588),  # 10
    (-15.572, 1.02, None),
    (-11.125, 1.8, 1.60342),
    (-17.734, 2.3, None),
    (INF, 1.0, 1.51633),
    (INF, 1.3, None),  # 15
    (INF, 0.7, 1.51633),
    (INF, 19.067335, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606207B2/embodiment-5")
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
