"""Reproduction lens, 5 elements, 1 mm, f/3.8. Optiland 0.7.1.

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
DISTANCE = 23.941  # of the object

ROWS = [  # radius, thickness, index
    (0.39886, 0.0862, 1.72),  # 1
    (-30.83273, 0.0402, None),
    (-0.8474, 0.0375, 1.72825),
    (0.43679, 0.0933, None),
    (-1.2216, 0.1215, 1.72),  # 5
    (-0.46499, 0.0055, None),
    (0.81632, 0.1141, 1.713),
    (22.60417, 0.14, None),
    (-15.74723, 0.0513, 1.57501),
    (0.88025, 0.518976, None),  # 10
    (INF, 0.1162, 1.51633),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4464024A/example-4")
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
