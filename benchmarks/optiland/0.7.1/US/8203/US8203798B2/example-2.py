"""Endoscope objective with focusing, 8 elements, 1.29 mm, f/6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9
EPD = 0.065  # no value depends on it

POSITIONS = {  # d9, d11
    1: (0.7, 0.35),
    2: (0.31, 0.74),
}


def rows(d9, d11):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.32, 1.88814),  # 1
        (1.035, 1.09, None),
        (-2.902, 1.37, 1.77621),
        (-2.667, 0.03, None),
        (3.461, 0.9, 1.74435),  # 5
        (-4.01, 0.09, None),
        (1.69, 0.31, 1.85504),
        (1.137, 0.08, None),
        (INF, d9, None),
        (-3.617, 1.32, 1.48915),  # 10
        (-1.815, d11, None),
        (4.73, 0.32, 1.93429),
        (2.4, 1.63, 1.48915),
        (-1.919, 0.34, 1.70442),
        (-2.988, 0.15, None),  # 15
        (INF, 0.3, 1.52498),
        (INF, 0.51, None),
        (INF, 0.75, 1.51825),
        (INF, 0.5, 1.50801),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8203798B2/example-2")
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
