"""Camera lens, 5 elements, 5.148 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.26  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 1.0, 1.7),  # 1
    (5.015, 5.73, None),
    (13.001, 2.5, 1.81),
    (-36.655, 2.95, None),
    (-19.873, 1.63, 1.85),  # 5
    (5.626, 3.26, 1.68),
    (-8.756, 0.15, None),
    (INF, 0.31, None),
    (9.582, 1.88, 1.71),
    (INF, 1.5, None),  # 10
    (INF, 3.05, 1.52),
    (INF, 5.13, None),
    (INF, 0.65, 1.52),
    (INF, 0.42, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7639433B1/table-1")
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
