"""Endoscope objective, 9 elements, 1 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5, 1.88815),  # 1
    (1.7216, 1.46, None),
    (INF, 0.57, 1.523),
    (INF, 0.35, None),
    (-8.5506, 0.72, 1.88815),  # 5
    (2.0726, 2.01, 1.85504),
    (INF, 0.47, None),
    (2.0507, 0.92, 1.48915),
    (2.1645, 1.67, None),
    (INF, 0.07, None),  # 10
    (INF, 0.12, 2.31649),
    (INF, 0.18, 1.51825),
    (INF, 0.03, None),
    (3.8932, 1.15, 1.65222),
    (-1.6009, 0.33, 2.01169),  # 15
    (-8.7901, 0.03, None),
    (INF, 0.82, 1.70442),
    (-2.9852, 0.03, None),
    (14.9972, 0.96, 1.48915),
    (-2.4888, 0.36, 1.93429),  # 20
    (-5.2167, 4.58, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11857158B2/example-5")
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
