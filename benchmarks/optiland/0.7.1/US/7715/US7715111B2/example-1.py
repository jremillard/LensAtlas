"""Zoom projection lens, 15 elements, focal length 1 to 1.316. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d17, d19, d26, d30
    1: (0.412, 0.006, 0.838, 0.019, 0.006, 0.0004453483),
    2: (0.099, 0.237, 0.146, 0.593, 0.207, -0.0002997574),
}


def rows(d8, d13, d17, d19, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (1.787, 0.225, 1.8061),  # 1
        (5.808, 0.004, None),
        (2.013, 0.062, 1.4875),
        (0.879, 0.273, None),
        (7.377, 0.054, 1.4875),  # 5
        (0.994, 0.319, None),
        (-1.36, 0.059, 1.5317),
        (-10.868, d8, None),
        (-4.403, 0.056, 1.8052),
        (1.196, 0.335, 1.7015),  # 10
        (-1.804, 0.004, None),
        (1.501, 0.176, 1.7725),
        (-32.623, d13, None),
        (1.034, 0.175, 1.7283),
        (INF, 0.027, None),  # 15
        (INF, 0.04, 1.6889),
        (0.828, d17, None),
        (5.638, 0.048, 1.6204),
        (-5.638, d19, None),
        (3.348, 0.032, 1.4875),  # 20
        (1.183, 0.156, None),
        (-0.596, 0.041, 1.7174),
        (2.262, 0.227, 1.497),
        (-0.843, 0.004, None),
        (10.591, 0.181, 1.713),  # 25
        (-1.296, d26, None),
        (1.75, 0.165, 1.7859),
        (-8.02, 0.346, None),
        (INF, 0.907, 1.5163),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715111B2/example-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
