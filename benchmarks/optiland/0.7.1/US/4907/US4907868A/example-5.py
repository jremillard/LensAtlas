"""Telephoto lens, 12 elements, 300 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (97.88, 19.44, 1.43387),  # 1
    (-630.88, 1.23, None),
    (94.95, 19.13, 1.497),
    (-318.56, 1.14, None),
    (-284.75, 5.63, 1.7859),  # 5
    (305.84, 0.51, None),
    (52.82, 6.14, 1.60342),
    (42.62, 39.76, None),
    (-353.43, 6.14, 1.80518),
    (-94.16, 2.56, 1.6134),  # 10
    (80.7, 30.0, None),
    (1142.13, 5.83, 1.5927),
    (-52.75, 0.02, None),
    (-54.94, 2.05, 1.7725),
    (188.55, 6.74, None),  # 15
    (149.91, 4.09, 1.497),
    (-147.38, 2.52, None),
    (-49.73, 1.53, 1.72047),
    (-2047.48, 14.64, None),
    (-166.11, 5.11, 1.6968),  # 20
    (-53.67, 0.1, None),
    (174.48, 4.09, 1.618),
    (-292.28, 120.025527, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4907868A/example-5")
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
