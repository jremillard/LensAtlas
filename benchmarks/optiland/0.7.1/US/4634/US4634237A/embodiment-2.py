"""Zoom lens, 20 elements, 9.26 to 134 mm, f/1.6 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.46  # no value depends on it

POSITIONS = {  # d8, d16, d19, d35
    1: (0.64, 42.64, 7.47, 44.05531),
    2: (29.4, 10.15, 11.14, 44.10012),
    3: (42.7, 3.13, 4.83, 44.62599),
}


def rows(d8, d16, d19, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (-540.94, 2.4, 1.7847),  # 1
        (100.48, 6.3, None),
        (199.8, 9.4, 1.59319),
        (-133.87, 0.2, None),
        (73.29, 10.5, 1.59319),  # 5
        (-469.81, 0.2, None),
        (55.58, 6.2, 1.59319),
        (121.99, d8, None),
        (36.53, 1.0, 1.88069),
        (17.37, 4.2, None),  # 10
        (-129.06, 0.9, 1.88069),
        (17.29, 3.2, 1.86074),
        (82.27, 2.8, None),
        (-19.29, 0.9, 1.88069),
        (59.88, 3.0, 1.86074),  # 15
        (-41.83, d16, None),
        (-24.04, 0.9, 1.77279),
        (27.95, 4.0, 1.80518),
        (-1642.96, d19, None),
        (-127.31, 5.3, 1.5186),  # 20
        (-27.04, 0.2, None),
        (217.27, 4.1, 1.5186),
        (-63.27, 0.2, None),
        (46.58, 7.3, 1.49782),
        (-76.47, 1.3, None),  # 25
        (-52.1, 1.5, 1.88069),
        (-3334.08, 42.6, None),
        (115.63, 2.0, 1.8858),
        (42.22, 9.3, 1.4645),
        (-38.84, 0.2, None),  # 30
        (164.66, 2.0, 1.88069),
        (30.25, 8.8, 1.4645),
        (-106.79, 0.2, None),
        (28.37, 6.2, 1.49782),
        (139.01, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4634237A/embodiment-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:8]))
out["f_g2"] = focal_length(build(table[8:16]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
