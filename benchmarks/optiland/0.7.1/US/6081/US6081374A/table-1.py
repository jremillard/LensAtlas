"""Lens of an electronic camera with a finder branch, 4.23 mm, f/2.5, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.21  # no value depends on it

ROWS = [  # radius, thickness, index
    (21.083, 2.05, 1.80518),  # 1
    (-300.0, 0.1, None),
    (11.634, 1.0, 1.804),
    (5.249, 2.29, None),
    (-10.075, 0.8, 1.7725),  # 5
    (-496.238, 10.45, None),
    (5.637, 1.2, 1.72342),
    (25.0, 0.3, None),
    (-9.26, 0.8, 1.69895),
    (7.04, 0.64, None),  # 10
    (-57.15, 1.1, 1.6516),
    (-8.873, 0.1, None),
    (11.525, 1.8, 1.58913),
    (-9.471, 0.8, None),
    (INF, 5.8, 1.51633),  # 15
    (INF, 0.8, None),
    (11.891, 2.0, 1.7725),
    (-11.891, 0.11, None),
    (-9.471, 0.8, 1.84666),
    (-165.0, 0.4, None),  # 20
    (INF, 1.2, 1.51633),
    (INF, 1.37, 1.49782),
    (INF, 0.1, None),
    (INF, 0.75, 1.51633),
    (INF, 1.19, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081374A/table-1")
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
