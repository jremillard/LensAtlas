"""Camera lens, 10 elements, 1 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.448, 0.354, 1.4745),  # 1
    (1.362, 0.774, None),
    (-67.69, 0.283, 1.4745),
    (1.499, 0.496, None),
    (-4.428, 0.701, 1.4745),  # 5
    (-2.219, 0.625, None),
    (6.153, 0.481, 1.4745),
    (-2.065, 1.293, None),
    (-1.476, 0.142, 1.4745),
    (-7.337, 0.115, None),  # 10
    (2.745, 0.608, 1.4449),
    (-0.948, 0.038, None),
    (-0.834, 0.156, 1.4745),
    (1.524, 0.068, None),
    (4.915, 0.495, 1.4449),  # 15
    (-1.248, 0.014, None),
    (2.308, 0.531, 1.4449),
    (-1.195, 0.15, None),
    (-1.173, 0.142, 1.4745),
    (-2.432, 0.2, None),  # 20
    (INF, 0.1, 1.4745),
    (INF, 1.273404, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754345A/embodiment-9")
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
