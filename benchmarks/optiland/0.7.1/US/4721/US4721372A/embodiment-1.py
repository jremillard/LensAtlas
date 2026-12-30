"""Endoscope objective, 10 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it
DISTANCE = 0.001435  # of the object

ROWS = [  # radius, thickness, index
    (INF, 1.385, 1.51633),  # 1
    (INF, 1.7313, None),
    (-3.7978, 0.7756, 1.755),
    (-2.5512, 0.1662, None),
    (7.9003, 1.662, 1.497),  # 5
    (-4.9723, 0.4571, None),
    (6.8767, 1.662, 1.43389),
    (-3.4598, 0.6925, 1.64769),
    (-6.7756, 0.4155, None),
    (3.9211, 1.2742, 1.497),  # 10
    (-5.464, 0.554, 1.74077),
    (10.0734, 1.2881, None),
    (-4.0748, 0.4155, 1.71736),
    (1.8283, 0.831, 1.497),
    (7.9155, 0.1385, None),  # 15
    (2.1662, 1.3158, 1.7618),
    (-1.795, 0.8033, 1.6935),
    (1.2922, 25.8664, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4721372A/embodiment-1")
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
out["m"] = magnification(lens)
print(json.dumps(out))
