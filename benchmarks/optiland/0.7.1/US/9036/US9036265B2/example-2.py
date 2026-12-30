"""Telephoto lens, 15 elements, 585.1 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (231.936, 19.37, 1.497),  # 1
    (-832.138, 42.11, None),
    (150.208, 14.22, 1.497),
    (2233.737, 2.67, None),
    (-937.909, 5.9, 1.83481),  # 5
    (242.16, 39.21, None),
    (114.021, 14.31, 1.43387),
    (5076.068, 0.5, None),
    (83.383, 5.0, 1.51633),
    (64.57, 45.77, None),  # 10
    (542.338, 5.22, 1.80518),
    (-259.855, 3.3, 1.83481),
    (131.034, 88.42, None),
    (INF, 10.55, None),
    (129.417, 2.0, 1.84666),  # 15
    (67.394, 11.02, 1.60311),
    (-398.893, 11.22, None),
    (98.335, 3.79, 1.84666),
    (-615.504, 1.65, 1.60311),
    (48.88, 3.88, None),  # 20
    (-153.84, 1.6, 1.804),
    (107.741, 1.29, None),
    (101.203, 3.0, 1.72),
    (-655.824, 42.0, None),
    (71.399, 4.27, 1.7495),  # 25
    (676.944, 1.9, 1.84666),
    (104.236, 83.15, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9036265B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
