"""Projection lens, 14 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (60.251, 3.0, 1.5168),  # 1
    (-1021.642, 1.15, None),
    (27.757, 1.2, 1.80518),
    (12.265, 3.8, None),
    (67.545, 1.2, 1.80518),  # 5
    (16.521, 4.8, None),
    (-36.351, 3.2, 1.8042),
    (24.151, 5.9, 1.76182),
    (-21.573, 1.72, None),
    (-13.602, 1.4, 1.5168),  # 10
    (-28.595, 0.1, None),
    (-48.659, 6.5, 1.5168),
    (-17.943, 25.44, None),
    (3189.749, 5.5, 1.5168),
    (-32.148, 3.23, None),  # 15
    (68.321, 6.41, 1.5168),
    (-18.692, 3.5, 1.8042),
    (50.349, 1.99, None),
    (42.917, 6.5, 1.5168),
    (-26.489, 0.2, None),  # 20
    (42.375, 1.4, 1.8061),
    (16.536, 6.04, 1.5168),
    (-323.311, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.66, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6357049, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7486450B2/table-2")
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
