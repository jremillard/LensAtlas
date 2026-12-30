"""Projection television lens with field lens, 13.5 mm F/2.4, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 0.68  # no value depends on it
DISTANCE = 1118.0  # of the object

ROWS = [  # radius, thickness, index
    (66.55664, 1.39602, 1.7552),  # 1
    (48.17361, 9.819651, None),
    (64.88495, 1.225052, 1.78472),
    (46.04444, 11.56983, None),
    (85.12604, 11.63982, 1.78472),  # 5
    (-433.142, 3.959718, None),
    (74.70599, 6.875928, 1.61272),
    (24.71763, 14.08488, None),
    (-65.09552, 1.199965, 1.56384),
    (39.22473, 18.55041, None),  # 10
    (201.802, 10.03459, 1.607379),
    (-37.31416, 1.15046, None),
    (1414.075, 3.459921, 1.5938),
    (25.24892, 26.55668, None),
    (50.76836, 8.201274, 1.7225),  # 15
    (-296.2097, 6.813572, None),
    (-49.5808, 24.36209, 1.56883),
    (-43.72033, 7.288297, None),
    (-66.22138, 6.101627, 1.805177),
    (40.37864, 5.084779, 1.511121),  # 20
    (-47.05701, 0.3888299, None),
    (-150.0719, 1.284551, 1.61293),
    (-98.51202, 1.811819, None),
    (61.11409, 18.39878, 1.743997),
    (-226.3197, 50.00001, None),  # 25
    (23.8, 5.0, 1.43875),
    (INF, 4.571828, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6577455B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_front"] = focal_length(build(ROWS[0:25]))
print(json.dumps(out))
