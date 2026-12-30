"""Endoscope objective with focusing, 8 elements, 1.28 mm, f/6.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8
EPD = 0.064  # no value depends on it

POSITIONS = {  # d8, d10
    1: (1.42, 0.23),
    2: (1.17, 0.48),
}


def rows(d8, d10):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.32, 1.88814),  # 1
        (1.115, 1.59, None),
        (-26.666, 1.21, 1.77621),
        (-2.065, 0.02, None),
        (1.662, 0.28, 1.77621),  # 5
        (1.83, 0.36, 1.93429),
        (1.239, 0.18, None),
        (INF, d8, None),
        (INF, 1.06, 1.48915),
        (-1.735, d10, None),  # 10
        (-1.97, 0.36, 1.58482),
        (-2.281, 0.07, None),
        (4.155, 1.1, 1.48915),
        (-2.021, 0.32, 1.93429),
        (-4.362, 0.23, None),  # 15
        (INF, 0.3, 1.52498),
        (INF, 0.51, None),
        (INF, 0.75, 1.51825),
        (INF, 0.49, 1.50801),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8203798B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
