"""Lens for inspection cameras, 35 mm f/2, example 2. Optiland 0.7.1.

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
    (33.699, 4.2, 1.618),  # 1
    (-85.029, 0.3, None),
    (13.767, 2.03, 1.85026),
    (18.202, 1.12, None),
    (17.573, 1.2, 1.6398),  # 5
    (9.371, 3.29, None),
    (INF, 3.2, None),
    (-13.196, 4.5, 1.69895),
    (20.259, 6.24, 1.713),
    (-19.083, 0.3, None),  # 10
    (39.632, 2.21, 1.83481),
    (-90.398, 2.0, None),
    (107.71, 1.2, 1.68893),
    (12.709, 4.08, None),
    (-11.684, 1.2, 1.51633),  # 15
    (-18.623, 0.3, None),
    (36.981, 3.49, 1.8515),
    (-26.913, 15.34, None),
    (INF, 0.75, 1.51633),
    (INF, 0.9970042, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11009688B2/example-2")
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
