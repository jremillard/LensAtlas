"""Projection lens, 9 elements, 75.11 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (233.984, 3.0, 1.51884),  # 1
    (48.513, 7.0, None),
    (66.115, 10.0, 1.60621),
    (-1485.5, 10.0, None),
    (INF, 18.0, 1.51884),  # 5
    (INF, 18.0, 1.51884),
    (INF, 5.0, None),
    (72.835, 8.25, 1.77735),
    (-363.45, 0.2, None),
    (82.338, 7.63, 1.77735),  # 10
    (-790.3, 4.86, None),
    (-202.748, 2.0, 1.81499),
    (43.292, 13.61, None),
    (-32.656, 2.0, 1.65364),
    (1613.337, 4.3, None),  # 15
    (-70.069, 9.67, 1.77735),
    (-38.001, 0.2, None),
    (-694.527, 4.65, 1.77735),
    (-138.281, 0.2, None),
    (83.705, 10.3, 1.77735),  # 20
    (-307.197, 5.0, None),
    (INF, 56.0, 1.51884),
    (INF, 1.987202, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5552938A/embodiment-6")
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
