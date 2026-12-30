"""Endoscope objective, 5 elements, 1 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.159, 0.572, 1.883),  # 1
    (0.922, 0.575, None),
    (INF, 0.819, 1.92286),
    (-4.537, 0.184, None),
    (INF, 0.095, None),  # 5
    (-1.483, 1.02, 1.72916),
    (-1.162, 0.239, None),
    (4.282, 0.363, 1.92286),
    (1.669, 1.432, 1.72916),
    (-2.952, 0.725, None),  # 10
    (INF, 1.189, 1.51633),
    (INF, 0.357, 1.51),
    (INF, -0.027448, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9140888B2/example-2")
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
