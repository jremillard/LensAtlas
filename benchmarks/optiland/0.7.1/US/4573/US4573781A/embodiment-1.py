"""Viewfinder with two image planes, 15 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 43.48, 1.51633),  # 1
    (INF, 1.45, None),
    (769.013, 1.0, 1.834),
    (12.444, 4.0, 1.54739),
    (-27.782, 0.15, None),  # 5
    (37.282, 1.7, 1.51633),
    (-123.684, 1.5, None),
    (INF, 23.0, 1.51633),
    (INF, 1.5, None),
    (418.588, 2.2, 1.60311),  # 10
    (-23.049, 0.15, None),
    (14.155, 1.0, 1.80518),
    (8.482, 4.2, 1.60311),
    (65.792, 22.53, None),
    (-9.12, 1.0, 1.7725),  # 15
    (INF, 0.65, None),
    (INF, 1.53, 1.51633),
    (INF, 0.6, None),
    (INF, 4.5, 1.804),
    (-9.999, 20.0, None),  # 20
    (-13.541, 2.5, 1.60311),
    (-12.77, 0.15, None),
    (-83.756, 3.3, 1.60311),
    (-33.338, 0.15, None),
    (21.625, 4.6, 1.60311),  # 25
    (-17.208, 1.0, 1.71736),
    (74.842, 0.0, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4573781A/embodiment-1")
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
out["f_eyepiece"] = focal_length(build(ROWS[18:27]))
print(json.dumps(out))
