"""Projection lens for measuring shapes with light patterns, 12 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.6  # no value depends on it

ROWS = [  # radius, thickness, index
    (-2038.69, 1.2, 1.62),  # 1
    (20.45, 12.49, None),
    (69.67, 3.77, 1.755),
    (-45.06, 0.5, None),
    (31.87, 2.49, 1.755),  # 5
    (72.98, 1.88, None),
    (23.65, 1.2, 1.487),
    (7.94, 6.95, None),
    (-18.15, 5.0, 1.742),
    (-9.48, 0.01, 1.742),  # 10
    (-9.48, 1.2, 1.755),
    (-58.97, 1.5, None),
    (228.53, 2.31, 1.487),
    (-15.19, -0.5, None),
    (INF, 14.72, None),  # 15
    (INF, 1.2, 1.755),
    (41.86, 1.62, None),
    (-191.32, 3.3, 1.744),
    (-23.82, 0.5, None),
    (32.72, 3.65, 1.744),  # 20
    (-88.66, 2.13, None),
    (INF, 23.64, 1.517),
    (INF, 2.0, None),
    (INF, 1.05, 1.507),
    (INF, 1.11, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US9658056B2/embodiment-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["fA"] = focal_length(build(ROWS[0:2]))
out["fB"] = focal_length(build(ROWS[2:4]))
out["pupil"] = None  # this program cannot calculate it
print(json.dumps(out))
