"""Zoom telescope or binocular, 6.1 to 11.9 times. Optiland 0.7.1.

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

POSITIONS = {  # d7, d9, d14
    1: (14.31, 10.23, 13.37),
    2: (7.77, 22.23, 7.9),
    3: (4.61, 31.36, 1.93),
}


def rows(d7, d9, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (57.232, 4.99, 1.51633),  # 1
        (-36.823, 1.45, 1.62004),
        (-116.59, 25.89, None),
        (INF, 29.93, 1.56883),
        (INF, 1.81, None),  # 5
        (INF, 29.93, 1.56883),
        (INF, d7, None),
        (-41.54, 1.18, 1.51633),
        (26.168, d9, None),
        (55.235, 1.18, 1.80518),  # 10
        (10.857, 5.62, 1.713),
        (-22.194, 0.36, None),
        (145.117, 2.63, 1.51633),
        (-26.719, d14, None),
        (19.391, 2.36, 1.51633),  # 15
        (141.943, 10.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5140467A/example-2")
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
out["f_objective_1"] = focal_length(build(table[0:9]))
out["f_eyepiece_1"] = focal_length(build(table[9:16]))
table = rows(*POSITIONS[2])
out["f_objective_2"] = focal_length(build(table[0:9]))
out["f_eyepiece_2"] = focal_length(build(table[9:16]))
table = rows(*POSITIONS[3])
out["f_objective_3"] = focal_length(build(table[0:9]))
out["f_eyepiece_3"] = focal_length(build(table[9:16]))
print(json.dumps(out))
