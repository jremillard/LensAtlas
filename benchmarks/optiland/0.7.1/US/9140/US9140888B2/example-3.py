"""Endoscope objective, 6 elements, 1 mm, f/5.6. Optiland 0.7.1.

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
    (3.942, 0.515, 1.883),  # 1
    (0.834, 0.565, None),
    (INF, 1.027, 1.92286),
    (-5.772, 0.005, None),
    (INF, 0.103, None),  # 5
    (-1.808, 0.965, 1.72916),
    (-1.396, 0.057, None),
    (25.359, 0.582, 1.51633),
    (-4.759, 0.057, None),
    (3.379, 0.343, 1.92286),  # 10
    (1.543, 1.44, 1.72916),
    (-5.612, 0.636, None),
    (INF, 1.144, 1.51633),
    (INF, 0.343, 1.51),
    (INF, -0.031563, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9140888B2/example-3")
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
