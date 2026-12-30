"""Reproduction lens, 6 elements, 100 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 184.471334  # of the object

ROWS = [  # radius, thickness, index
    (26.997, 5.519, 1.72),  # 1
    (119.987, 0.064, None),
    (129.506, 3.56, 1.64769),
    (20.733, 2.4, None),
    (31.998, 2.88, 1.6935),  # 5
    (50.194, 2.4, None),
    (INF, 2.4, None),
    (-50.194, 2.88, 1.6935),
    (-31.998, 2.4, None),
    (-20.733, 3.56, 1.64769),  # 10
    (-129.506, 0.064, None),
    (-119.987, 5.519, 1.72),
    (-26.997, 184.471334, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4345823A/lens-table-1")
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
out["m"] = abs(magnification(lens))
print(json.dumps(out))
