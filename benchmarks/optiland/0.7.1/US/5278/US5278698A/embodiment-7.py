"""Projection lens, 6 elements, 42.03 mm, f/4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (119.336, 3.0, 1.7725),  # 1
    (36.603, 33.144, None),
    (-462.615, 4.0, 1.7859),
    (61.106, 2.236, None),
    (-170.162, 4.882, 1.7552),  # 5
    (-41.891, 66.662, None),
    (-220.967, 3.0, 1.80518),
    (80.924, 1.506, None),
    (103.522, 6.484, 1.51633),
    (-59.681, 0.0, None),  # 10
    (178.571, 7.205, 1.51633),
    (-56.225, 119.9501, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5278698A/embodiment-7")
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
