"""Albada viewfinder with a half mirror, 4 elements, 0.42 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (243.335, 1.5, 1.49176),  # 1
    (13.618, 3.88, None),
    (-34.254, 2.0, 1.49176),
    (94.275, 14.57, None),
    (INF, 3.0, 1.49176),  # 5
    (-28.637, 9.58, None),
    (66.676, 1.96, 1.49176),
    (INF, 15.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5317451A/embodiment-2")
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
out["fo"] = focal_length(build(ROWS[0:4]))
out["fe"] = focal_length(build(ROWS[4:8]))
radius, thickness, index = ROWS[0]
out["element_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
radius, thickness, index = ROWS[2]
out["element_2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)]))
radius, thickness, index = ROWS[4]
out["element_3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)]))
radius, thickness, index = ROWS[6]
out["element_4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)]))
out["angular_magnification"] = None  # this program cannot calculate it
print(json.dumps(out))
