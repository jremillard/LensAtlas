"""Symmetrical lens for color copies with a filter in the middle, 280 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 497.82  # of the object

ROWS = [  # radius, thickness, index
    (63.5292, 17.97062, 1.63854),  # 1
    (INF, 3.783808, None),
    (-1047.838, 3.094952, 1.58215),
    (49.63476, 6.988576, None),
    (90.30532, 7.288092, 1.60729),  # 5
    (158.1714, 19.46818, None),
    (INF, 5.990208, 1.51633),
    (INF, 14.23674, None),
    (-158.1714, 7.288092, 1.60729),
    (-90.30532, 6.988576, None),  # 10
    (-49.63476, 3.094952, 1.58215),
    (1047.838, 3.783808, None),
    (INF, 17.97062, 1.63854),
    (-63.5292, 497.82, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4013348A/claim-1")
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
