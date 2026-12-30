"""Zoom lens, 14 elements, 5.97 to 56.3 mm, f/1.2 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d11, d13, d31
    1: (0.86, 23.25, 4.96, 4.901546),
    2: (24.08, 4.2, 0.79, 4.894436),
}


def rows(d5, d11, d13, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (73.562, 1.5, 1.80518),  # 1
        (30.517, 8.02, 1.62041),
        (-451.012, 0.1, None),
        (30.134, 4.58, 1.7725),
        (98.137, d5, None),  # 5
        (52.445, 1.2, 1.804),
        (7.519, 3.85, None),
        (-16.739, 1.2, 1.7725),
        (37.727, 0.1, None),
        (18.98, 2.08, 1.84666),  # 10
        (-80.922, d11, None),
        (-23.3, 1.2, 1.6968),
        (-382.905, d13, None),
        (INF, 0.5, 1.51633),
        (INF, 3.8, None),  # 15
        (78.0, 4.36, 1.7725),
        (-23.725, 0.1, None),
        (20.382, 4.39, 1.51633),
        (-65.0, 2.49, None),
        (-20.65, 1.2, 1.84666),  # 20
        (INF, 0.1, None),
        (11.652, 4.64, 1.51633),
        (102.957, 3.93, None),
        (29.21, 1.2, 1.834),
        (7.6, 1.33, None),  # 25
        (15.243, 2.31, 1.51633),
        (-44.7, 0.1, None),
        (24.854, 2.05, 1.51633),
        (-29.92, 1.0, None),
        (INF, 4.7, 1.49782),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5282089A/example-1")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
