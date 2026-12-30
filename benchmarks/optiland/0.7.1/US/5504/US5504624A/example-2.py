"""Zoom telescope or binocular with separate dioptre setting, 7.0 to 15.0 times. Optiland 0.7.1.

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

POSITIONS = {  # d7, d9, d11, d14
    1: (18.84, 9.09, 12.39, 4.0),
    2: (13.92, 19.85, 6.54, 4.0),
    3: (11.57, 27.87, 0.89, 4.0),
}


def rows(d7, d9, d11, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (67.982, 5.59, 1.51009),  # 1
        (-47.887, 1.8, 1.62364),
        (-161.038, 40.7, None),
        (INF, 34.0, 1.56883),
        (INF, 2.0, None),  # 5
        (INF, 33.0, 1.56883),
        (INF, d7, None),
        (-26.742, 1.34, 1.51633),
        (22.235, d9, None),
        (41.073, 5.0, 1.713),  # 10
        (-19.675, d11, None),
        (20.784, 5.88, 1.60311),
        (-11.072, 1.3, 1.76182),
        (89.368, d14, None),
        (19.736, 3.0, 1.51633),  # 15
        (-484.218, 10.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5504624A/example-2")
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
