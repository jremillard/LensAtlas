"""Copying lens, 6 elements, 100.084 mm, f/16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 189.331751  # of the object

ROWS = [  # radius, thickness, index
    (24.183, 4.831, 1.64),  # 1
    (30.987, 0.077, None),
    (25.591, 3.962, 1.57798),
    (17.487, 0.659, None),
    (-33.728, 2.837, 1.48491),  # 5
    (-23.731, 1.316, None),
    (23.731, 2.837, 1.48491),
    (33.728, 0.659, None),
    (-17.487, 3.962, 1.57798),
    (-25.591, 0.077, None),  # 10
    (-30.987, 4.831, 1.64),
    (-24.183, 189.331751, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4753522A/example-2-hot")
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
