"""Projection lens, 6 elements, 31.3 mm, f/2.2. Optiland 0.7.1.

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
    (26.78, 9.13, 1.697),  # 1
    (-42.95, 1.08, None),
    (-30.95, 3.38, 1.57501),
    (11.46, 4.17, None),
    (-11.816, 7.86, 1.8061),  # 5
    (-16.94, 0.3, None),
    (INF, 0.3, None),
    (24.019, 3.8, 1.497),
    (-52.402, 8.46, None),
    (30.349, 4.75, 1.71736),  # 10
    (14.095, 1.43, None),
    (16.708, 10.74, 1.497),
    (-37.443, 1.47, None),
    (INF, 20.0, 1.58913),
    (INF, 6.0, None),  # 15
    (INF, 1.1, 1.51823),
    (INF, 3.95, None),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11209632B2/example-9")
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
