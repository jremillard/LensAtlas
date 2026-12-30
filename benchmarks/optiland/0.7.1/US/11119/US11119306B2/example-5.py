"""Endoscope objective, 6 elements, 2.39 mm, f/2.354. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12
EPD = 0.12  # no value depends on it
DISTANCE = 0.6  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.51825),  # 1
    (INF, 1.0, None),
    (INF, 1.68, 1.55098),
    (INF, 0.7, None),
    (INF, 0.65, 1.88815),  # 5
    (-5.47, 0.08, None),
    (7.242, 1.3, 1.59143),
    (-2.526, 0.5, 1.85504),
    (-11.281, 0.18, None),
    (7.543, 3.06, 1.73234),  # 10
    (-7.543, 0.65, None),
    (INF, 0.03, None),
    (INF, 0.3, 1.523),
    (INF, 0.56, None),
    (3.853, 1.9, 1.88815),  # 15
    (INF, 0.13, None),
    (-2.762, 0.5, 1.88815),
    (INF, 0.73, None),
    (INF, 0.45, 1.51825),
    (INF, 0.4, 1.51825),  # 20
    (INF, 0.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11119306B2/example-5")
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
