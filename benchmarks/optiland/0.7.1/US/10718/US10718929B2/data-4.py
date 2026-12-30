"""Telephoto lens, 16 elements, 588 mm, f/4.12. Optiland 0.7.1.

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
    (285.176, 12.69, 1.59349),  # 1
    (-4767.657, 161.04, None),
    (122.017, 15.58, 1.43387),
    (-233.175, 0.0, None),
    (-238.384, 1.6, 1.8061),  # 5
    (141.021, 0.15, None),
    (93.182, 10.34, 1.43387),
    (377.979, 45.03, None),
    (80.811, 5.76, 1.84666),
    (182.524, 0.15, None),  # 10
    (120.397, 2.0, 1.8042),
    (44.703, 13.45, 1.437),
    (642.625, 15.35, None),
    (INF, 3.49, None),
    (491.75, 1.6, 1.59349),  # 15
    (62.367, 38.06, None),
    (325.083, 1.5, 1.89286),
    (59.275, 4.64, 1.738),
    (-214.466, 1.0, None),
    (74.22, 4.0, 1.80518),  # 20
    (-119.987, 1.3, 1.59349),
    (41.29, 4.13, None),
    (-102.097, 1.3, 1.816),
    (85.886, 3.79, None),
    (68.86, 5.13, 1.85478),  # 25
    (2687.062, 30.08, None),
    (99.601, 9.53, 1.66565),
    (-56.296, 1.5, 1.89286),
    (979.304, 5.25, None),
    (INF, 2.2, 1.51633),  # 30
    (INF, 73.9, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10718929B2/data-4")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[28:-1])
print(json.dumps(out))
