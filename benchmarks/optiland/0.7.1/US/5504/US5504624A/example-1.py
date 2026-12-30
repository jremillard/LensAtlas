"""Zoom telescope or binocular with separate dioptre setting, 5.9 to 11.6 times. Optiland 0.7.1.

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

POSITIONS = {  # d7, d9, d12
    1: (12.2, 8.2, 14.96),
    2: (7.61, 18.72, 9.02),
    3: (5.51, 25.54, 4.3),
}


def rows(d7, d9, d12):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (52.948, 4.63, 1.51633),  # 1
        (-34.372, 1.35, 1.62004),
        (-115.196, 25.05, None),
        (INF, 28.64, 1.56883),
        (INF, 1.68, None),  # 5
        (INF, 28.64, 1.56883),
        (INF, d7, None),
        (-46.072, 1.1, 1.51633),
        (18.902, d9, None),
        (49.608, 1.1, 1.80518),  # 10
        (9.04, 5.47, 1.713),
        (-14.836, d12, None),
        (17.088, 2.19, 1.51633),
        (-66.424, 10.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5504624A/example-1")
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
out["f_eyepiece_1"] = focal_length(build(table[9:14]))
table = rows(*POSITIONS[2])
out["f_objective_2"] = focal_length(build(table[0:9]))
out["f_eyepiece_2"] = focal_length(build(table[9:14]))
table = rows(*POSITIONS[3])
out["f_objective_3"] = focal_length(build(table[0:9]))
out["f_eyepiece_3"] = focal_length(build(table[9:14]))
print(json.dumps(out))
