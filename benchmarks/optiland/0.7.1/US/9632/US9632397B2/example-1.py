"""Relay lens, 8 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 0.0001  # of the object

ROWS = [  # radius, thickness, index
    (INF, 2.3, 1.5168),  # 1
    (INF, 3.0, None),
    (INF, 0.7, 1.5168),
    (INF, 4.0, None),
    (-220.0, 4.0, 1.84666),  # 5
    (-52.9245, 45.0, None),
    (35.38369, 4.5, 1.8044),
    (INF, 0.5, None),
    (14.66884, 6.5, 1.79952),
    (INF, 1.2, 1.76182),  # 10
    (9.389741, 6.16, None),
    (INF, 6.16, None),
    (-9.38974, 1.2, 1.76182),
    (INF, 6.5, 1.79952),
    (-14.6688, 0.5, None),  # 15
    (INF, 4.5, 1.8044),
    (-35.3837, 45.0, None),
    (52.9, 4.0, 1.84666),
    (220.0, 4.0, None),
    (INF, 0.7, 1.5168),  # 20
    (INF, 3.0, None),
    (INF, 2.3, 1.5168),
    (INF, 0.0, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9632397B2/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
