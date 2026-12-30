"""Zoom lens, 11 elements, 6 to 12 mm, f/2.8 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.3  # no value depends on it

POSITIONS = {  # d8, d9, d21, d23
    1: (12.17, 7.39, 2.22, 0.01886613),
    2: (5.34, 5.41, 4.2, 0.02004508),
    3: (1.95, 2.64, 6.97, 0.02074389),
}


def rows(d8, d9, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (18.252, 4.2, 1.48749),  # 1
        (-500.886, 0.64, None),
        (32.822, 1.0, 1.816),
        (6.249, 3.0, None),
        (-36.462, 0.9, 1.7725),  # 5
        (31.77, 1.0, None),
        (13.171, 2.2, 1.84666),
        (34.834, d8, None),
        (INF, d9, None),
        (15.065, 2.13, 1.804),  # 10
        (-27.6, 0.1, None),
        (10.698, 2.08, 1.618),
        (-63.439, 0.23, None),
        (-21.324, 0.9, 1.80518),
        (16.011, 3.09, None),  # 15
        (13.27, 0.9, 1.84666),
        (7.193, 1.57, None),
        (35.053, 2.0, 1.816),
        (-31.74, 0.32, None),
        (11.075, 1.95, 1.7725),  # 20
        (18.01, d21, None),
        (INF, 5.0, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5910860A/example-2")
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
out["fg1"] = focal_length(build(table[0:8]))
out["fg2"] = focal_length(build(table[9:21]))
out["fe1"] = focal_length(build(table[0:2]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["ex_1"] = None  # this program cannot calculate it
out["ex_2"] = None  # this program cannot calculate it
out["ex_3"] = None  # this program cannot calculate it
print(json.dumps(out))
