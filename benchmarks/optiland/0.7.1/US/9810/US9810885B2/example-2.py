"""Camera lens, 7 elements, 5.35 mm, f/1.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

ROWS = [  # radius, thickness, index
    (11.502, 1.785, 1.883),  # 1
    (42.806, 0.1, None),
    (3.535, 0.861, 1.72916),
    (2.038, 1.336, None),
    (9.253, 2.169, 1.71736),  # 5
    (13.281, 0.1, None),
    (INF, 0.385, None),
    (-6.754, 0.8, 1.92286),
    (17.217, 1.672, 1.788),
    (-3.833, 0.227, None),  # 10
    (-19.867, 1.25, 1.816),
    (-8.7, 0.1, None),
    (7.544, 1.321, 1.816),
    (17.279, 2.724, None),
    (INF, 1.541, 1.51633),  # 15
    (INF, 0.1, None),
    (INF, 0.4, 1.51633),
    (INF, 0.130617, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9810885B2/example-2")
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
