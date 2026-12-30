"""Lens for measuring light directions, 4.816 mm, up to 80.2 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.24  # no value depends on it

ROWS = [  # radius, thickness, index
    (-7.282, 5.655, 1.8467),  # 1
    (-8.416, 0.2, None),
    (-16.951, 4.653, 1.7995),
    (-13.783, 0.2, None),
    (-61.743, 4.252, 1.834),  # 5
    (-28.714, 0.2, None),
    (104.609, 4.19, 1.834),
    (-119.381, 19.86, None),
    (28.318, 10.0, 1.7815),
    (20.188, 21.649, None),  # 10
    (130.935, 5.577, 1.8467),
    (-70.705, 112.231, None),
    (INF, 10.68, None),
    (317.745, 4.152, 1.7292),
    (-21.008, 1.0, 1.8467),  # 15
    (-62.094, 0.2, None),
    (31.571, 2.687, 1.755),
    (133.574, 25.0, None),
    (INF, 15.029, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US12298240B2/example-2-angles")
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
out["f1"] = focal_length(build(ROWS[0:8]))
out["fB1"] = None  # this program cannot calculate it
out["fB"] = None  # this program cannot calculate it
print(json.dumps(out))
