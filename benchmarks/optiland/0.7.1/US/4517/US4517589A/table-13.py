"""Reproduction lens, 7 elements, 100 mm, f/1.8. Optiland 0.7.1.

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
    (82.385, 12.58, 1.6935),  # 1
    (372.67, 0.13, None),
    (46.668, 18.25, 1.6935),
    (395.72, 7.08, 1.62588),
    (25.784, 31.6, None),  # 5
    (-29.351, 9.3, 1.69895),
    (170.67, 12.6, 1.6935),
    (-49.351, 0.2, None),
    (-488.46, 7.38, 1.6935),
    (-71.185, 0.17, None),  # 10
    (209.871, 10.0, 1.6935),
    (-160.0, 26.35, None),
    (INF, 38.67, 1.51633),
    (INF, 7.99253, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4517589A/table-13")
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
