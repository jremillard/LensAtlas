"""Projection lens, 7 elements, 30.6 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-47.538, 2.38, 1.51633),  # 1
    (-27.623, 0.3, None),
    (20.35, 4.79, 1.717),
    (-183.0, 0.85, None),
    (-46.369, 3.8, 1.57501),  # 5
    (10.518, 4.4, None),
    (-11.419, 8.38, 1.8061),
    (-17.099, 0.3, None),
    (INF, 0.3, None),
    (24.688, 6.16, 1.497),  # 10
    (-40.37, 4.55, None),
    (38.55, 3.4, 1.71736),
    (16.161, 0.65, None),
    (20.43, 7.58, 1.497),
    (-42.04, 1.47, None),  # 15
    (INF, 20.0, 1.58913),
    (INF, 6.0, None),
    (INF, 1.1, 1.51823),
    (INF, 3.95, None),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11209632B2/example-8")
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
