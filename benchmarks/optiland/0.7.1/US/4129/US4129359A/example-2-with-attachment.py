"""Camera lens with a 2x extending attachment behind it. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.1  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.75095, 0.062, 1.8061),  # 1
    (2.8513, 0.0058, None),
    (0.41975, 0.1532, 1.60342),
    (INF, 0.0291, 1.7552),
    (0.29326, 0.2576, None),  # 5
    (-0.28668, 0.0213, 1.72825),
    (8.7237, 0.0969, 1.8061),
    (-0.37713, 0.0019, None),
    (5.4811, 0.0581, 1.8061),
    (-0.89548, 0.018, None),  # 10
    (0.88916, 0.0678, 1.59551),
    (-0.70293, 0.0194, 1.883),
    (0.36473, 0.0136, None),
    (0.41664, 0.1163, 1.61293),
    (-0.39847, 0.0194, None),  # 15
    (-0.47409, 0.0194, 1.7725),
    (1.50314, 0.1801, None),
    (0.6812, 0.1686, 1.50657),
    (-0.68208, 0.0029, None),
    (-1.28661, 0.0252, 1.7725),  # 20
    (1.09957, 0.739145, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4129359A/example-2-with-attachment")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_a"] = focal_length(build(ROWS[10:21]))
print(json.dumps(out))
