"""Projection lens, 6 elements, 1 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.05  # no value depends on it
DISTANCE = 8.10985  # of the object

ROWS = [  # radius, thickness, index
    (0.4309, 0.1372, 1.72),  # 1
    (-3.3104, 0.1659, None),
    (-0.4118, 0.068, 1.80518),
    (0.5596, 0.1133, None),
    (-0.5297, 0.1596, 1.60311),  # 5
    (-0.4196, 0.0948, None),
    (1.2334, 0.1282, 1.697),
    (-0.7865, 0.1423, 1.72825),
    (-1.5704, 0.0168, None),
    (0.8342, 0.1341, 1.7725),  # 10
    (1.4571, 0.496193, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4441792A/example-14")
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
