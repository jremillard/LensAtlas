"""Zoom telescope, angular magnification 5.92 to 11.85. Optiland 0.7.1.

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
    1: (23.27, 7.03, 12.28),
    2: (14.41, 21.13, 7.04),
    3: (10.3, 31.71, 0.57),
}


def rows(d7, d9, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (63.811, 4.79, 1.51633),  # 1
        (-38.439, 1.31, 1.62004),
        (-117.465, 23.76, None),
        (INF, 33.26, 1.56883),
        (INF, 1.58, None),  # 5
        (INF, 30.09, 1.56883),
        (INF, d7, None),
        (-70.48, 1.31, 1.51633),
        (26.398, d9, None),
        (-322.719, 1.31, 1.80518),  # 10
        (11.419, 5.82, 1.713),
        (-23.749, 0.17, None),
        (55.56, 3.72, 1.51633),
        (-21.238, d14, None),
        (35.161, 2.56, 1.51633),  # 15
        (-54.737, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5311355A/example-1")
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
out["f0_1"] = focal_length(build(table[0:9]))
out["fe_1"] = focal_length(build(table[9:16]))
table = rows(*POSITIONS[2])
out["f0_2"] = focal_length(build(table[0:9]))
out["fe_2"] = focal_length(build(table[9:16]))
table = rows(*POSITIONS[3])
out["f0_3"] = focal_length(build(table[0:9]))
out["fe_3"] = focal_length(build(table[9:16]))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
