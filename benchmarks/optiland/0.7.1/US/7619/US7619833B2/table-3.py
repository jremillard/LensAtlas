"""Projection lens, 15 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (57.649, 2.7, 1.834),  # 1
    (202.227, 1.02, None),
    (38.659, 1.2, 1.834),
    (11.681, 4.81, None),
    (223.902, 1.2, 1.8042),  # 5
    (22.572, 3.63, None),
    (-28.346, 1.5, 1.834),
    (67.233, 6.1, 1.6727),
    (-25.129, 0.2, None),
    (-544.807, 3.33, 1.8042),  # 10
    (-36.855, 7.07, None),
    (-19.982, 3.07, 1.497),
    (-17.277, 28.34, None),
    (-160.352, 3.32, 1.497),
    (-26.279, 0.2, None),  # 15
    (-390.587, 2.35, 1.8061),
    (-49.798, 2.39, None),
    (-20.856, 1.0, 1.834),
    (19.832, 5.59, 1.6727),
    (-83.973, 0.2, None),  # 20
    (40.542, 6.44, 1.497),
    (-24.342, 0.21, None),
    (53.455, 1.2, 1.834),
    (17.134, 7.37, 1.48749),
    (-89.08, 34.0, None),  # 25
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.623779, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-3")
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
