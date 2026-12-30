"""Wide-angle lens, 10 elements, 1.725 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.086  # no value depends on it

ROWS = [  # radius, thickness, index
    (16.697, 1.0, 1.91082),  # 1
    (8.491, 2.942, None),
    (15.687, 1.0, 1.91082),
    (6.074, 3.027, None),
    (155.505, 1.0, 1.8061),  # 5
    (8.0, 2.057, None),
    (-19.852, 1.0, 1.497),
    (12.824, 3.0, 1.80809),
    (-10.935, 5.128, None),
    (7.303, 1.481, 1.6516),  # 10
    (-11.041, 0.5, None),
    (INF, 0.5, None),
    (-5.348, 1.884, 1.84666),
    (4.363, 3.0, 1.6228),
    (-5.063, 0.1, None),  # 15
    (14.44, 1.446, 1.62041),
    (-30.898, 0.1, None),
    (6.39, 1.488, 1.618),
    (13.496, 0.547, None),
    (INF, 1.8, 1.51633),  # 20
    (INF, 2.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10203487B2/example-4")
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
