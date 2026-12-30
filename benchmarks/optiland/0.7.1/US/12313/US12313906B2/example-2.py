"""Endoscope objective, 5 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5282, 1.882997),  # 1
    (1.4384, 0.8099, None),
    (-1.7653, 0.8803, 1.717362),
    (-1.8357, 0.9507, None),
    (INF, 3.1691, 1.882997),  # 5
    (INF, 0.3873, None),
    (4.2554, 1.2324, 1.48749),
    (-3.4103, 0.2289, None),
    (INF, 0.5282, 1.49557),
    (INF, 0.2289, None),  # 10
    (3.199, 1.5845, 1.51633),
    (-1.5388, 0.5282, 1.92286),
    (-2.9349, 0.8965, None),
    (INF, 0.581, 1.51633),
    (INF, 0.8803, 1.507),  # 15
    (INF, 0.0088, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12313906B2/example-2")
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
