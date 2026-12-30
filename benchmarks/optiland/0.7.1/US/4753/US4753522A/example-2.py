"""Copying lens, 6 elements, 100.003 mm, f/16. Optiland 0.7.1.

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
DISTANCE = 189.217966  # of the object

ROWS = [  # radius, thickness, index
    (24.183, 4.831, 1.64),  # 1
    (30.987, 0.077, None),
    (25.489, 3.946, 1.585),
    (17.417, 0.659, None),
    (-33.588, 2.825, 1.492),  # 5
    (-23.633, 1.316, None),
    (23.633, 2.825, 1.492),
    (33.588, 0.659, None),
    (-17.417, 3.946, 1.585),
    (-25.489, 0.077, None),  # 10
    (-30.987, 4.831, 1.64),
    (-24.183, 189.217966, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4753522A/example-2")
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
