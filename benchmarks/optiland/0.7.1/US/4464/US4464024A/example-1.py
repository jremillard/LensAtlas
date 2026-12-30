"""Reproduction lens, 6 elements, 1 mm, f/3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.05  # no value depends on it
DISTANCE = 23.8416  # of the object

ROWS = [  # radius, thickness, index
    (0.46185, 0.0788, 1.64769),  # 1
    (-2.10609, 0.0331, None),
    (-0.70501, 0.036, 1.74077),
    (0.51943, 0.1007, None),
    (-1.44966, 0.1587, 1.7859),  # 5
    (-0.5408, 0.0052, None),
    (1.28886, 0.1627, 1.7725),
    (-0.45533, 0.0497, 1.6668),
    (-6.9689, 0.1715, None),
    (3.71322, 0.0497, 1.53996),  # 10
    (0.66796, 0.536374, None),
    (INF, 0.1162, 1.51633),
    (INF, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4464024A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
