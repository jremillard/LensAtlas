"""Zoom telescope or binocular, 6.0 to 11.8 times. Optiland 0.7.1.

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
    1: (12.35, 9.55, 12.51),
    2: (5.78, 21.55, 7.07),
    3: (2.75, 30.82, 0.84),
}


def rows(d7, d9, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (64.573, 5.24, 1.51633),  # 1
        (-33.768, 1.52, 1.62004),
        (-95.352, 28.57, None),
        (INF, 32.38, 1.56883),
        (INF, 1.91, None),  # 5
        (INF, 28.57, 1.56883),
        (INF, d7, None),
        (-160.979, 1.24, 1.492),
        (14.802, d9, None),
        (-63.592, 1.24, 1.80518),  # 10
        (14.263, 6.57, 1.713),
        (-17.104, 0.38, None),
        (50.774, 3.52, 1.492),
        (-27.452, d14, None),
        (24.422, 2.67, 1.51633),  # 15
        (186.044, 10.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5140467A/example-3")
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
