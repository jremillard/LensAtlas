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
    (105.55, 18.85, 1.43387),  # 1
    (-471.95, 1.22, None),
    (104.11, 16.3, 1.497),
    (-623.4, 4.21, None),
    (-339.19, 5.6, 1.72047),  # 5
    (257.2, 15.28, None),
    (52.16, 6.11, 1.58913),
    (43.31, 31.15, None),
    (-185.15, 6.11, 1.80518),
    (-61.14, 2.55, 1.6134),  # 10
    (86.48, 28.21, None),
    (573.71, 6.42, 1.5927),
    (-53.11, 2.55, 1.7725),
    (270.99, 11.67, None),
    (48.54, 6.62, 1.618),  # 15
    (646.86, 10.22, None),
    (-155.78, 2.55, 1.72047),
    (54.73, 19.21, None),
    (251.7, 5.6, 1.60311),
    (-117.86, 4.95, None),  # 20
    (110.83, 5.6, 1.618),
    (-785.11, 89.731786, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4907868A/example-2")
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
