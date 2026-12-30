"""Camera lens, 11 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.5255, 0.1385, 1.60311),  # 1
    (12.069, 0.0081, None),
    (1.734, 0.0611, 1.64769),
    (0.5646, 0.2034, None),
    (1.7074, 0.0977, 1.51742),  # 5
    (5.5931, 0.0774, None),
    (3.6731, 0.0407, 1.60311),
    (0.6413, 0.1589, None),
    (1.416, 0.1222, 1.80518),
    (-4.4086, 0.5701, 1.60311),  # 10
    (5.0857, 0.0815, None),
    (2.828, 0.1711, 1.804),
    (-1.0858, 0.1173, None),
    (-1.1667, 0.0391, 1.80518),
    (1.8444, 0.054, None),  # 15
    (-5.5811, 0.0407, 1.80518),
    (4.0765, 0.1581, 1.6968),
    (-0.9331, 0.0061, None),
    (6.3838, 0.11, 1.7725),
    (-2.3104, 1.497579, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4188092A/example-3")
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
