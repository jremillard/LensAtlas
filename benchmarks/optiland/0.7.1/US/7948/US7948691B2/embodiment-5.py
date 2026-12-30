"""Telephoto lens, 15 elements, 294.99 mm, f/2.9. Optiland 0.7.1.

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
    (285.181, 10.7, 1.48749),  # 1
    (-365.28, 45.0, None),
    (77.2, 19.0, 1.43387),
    (-201.628, 0.12, None),
    (-211.919, 3.1, 1.65412),  # 5
    (185.49, 0.74, None),
    (68.27, 9.5, 1.43387),
    (241.309, 4.51, None),
    (49.323, 5.0, 1.51633),
    (36.974, 18.45, None),  # 10
    (-366.928, 4.05, 1.92286),
    (-98.774, 2.4, 1.7495),
    (101.913, 29.58, None),
    (INF, 5.56, None),
    (153.525, 1.33, 1.84666),  # 15
    (52.297, 5.67, 1.6516),
    (-178.69, 10.22, None),
    (80.489, 3.59, 1.84666),
    (-117.581, 1.8, 1.72916),
    (38.409, 5.45, None),  # 20
    (-114.99, 1.7, 1.834),
    (105.792, 4.62, None),
    (83.144, 3.75, 1.80518),
    (-362.882, 3.23, None),
    (118.635, 5.83, 1.7495),  # 25
    (-68.316, 1.61, 1.92286),
    (-658.596, 6.39, None),
    (INF, 2.0, 1.51633),
    (INF, 59.361234, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7948691B2/embodiment-5")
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
