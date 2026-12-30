"""Lens for inspection cameras, 35 mm f/2, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (41.437, 4.5, 1.59522),  # 1
    (-74.27, 0.3, None),
    (14.109, 2.38, 1.8515),
    (24.543, 0.93, None),
    (20.318, 1.2, 1.57501),  # 5
    (9.032, 3.36, None),
    (INF, 3.14, None),
    (-14.368, 4.5, 1.71736),
    (19.85, 5.81, 1.713),
    (-19.332, 0.3, None),  # 10
    (30.332, 2.19, 1.83481),
    (-140.123, 2.0, None),
    (55.096, 1.2, 1.71736),
    (10.299, 3.81, None),
    (-11.409, 3.22, 1.56384),  # 15
    (-19.411, 0.3, None),
    (28.933, 3.86, 1.8515),
    (-29.19, 11.89, None),
    (INF, 0.75, 1.51633),
    (INF, 1.004313, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11009688B2/example-4")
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
out["f1"] = None  # this program cannot calculate it
print(json.dumps(out))
