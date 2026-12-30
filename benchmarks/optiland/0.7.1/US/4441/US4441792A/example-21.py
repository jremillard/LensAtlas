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
DISTANCE = 8.113378  # of the object

ROWS = [  # radius, thickness, index
    (0.4133, 0.1413, 1.72),  # 1
    (-2.4883, 0.1479, None),
    (-0.4097, 0.0848, 1.80518),
    (0.5148, 0.1134, None),
    (-0.5332, 0.1512, 1.60311),  # 5
    (-0.4298, 0.1092, None),
    (1.1578, 0.1559, 1.697),
    (-2.0472, 0.1053, None),
    (0.9246, 0.0956, 1.7725),
    (-24.8952, 0.1017, 1.80518),  # 10
    (2.4866, 0.399703, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4441792A/example-21")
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
