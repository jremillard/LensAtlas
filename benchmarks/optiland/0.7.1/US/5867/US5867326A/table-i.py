"""Zoom projection lens for a liquid crystal projector, 10 elements, focal length 0.985 to 1.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.049  # no value depends on it

POSITIONS = {  # d8, d10, d18, d22
    1: (0.464, 0.216, 1.981, 1.14022e-05),
    2: (0.238, 0.247, 2.327, 0.002319441),
    3: (0.056, 0.3, 2.774, 0.0005493523),
}


def rows(d8, d10, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (3.803, 0.088, 1.62299),  # 1
        (-2.063, 0.002, None),
        (1.764, 0.045, 1.62041),
        (0.501, 0.17, None),
        (-0.564, 0.034, 1.63854),  # 5
        (1.041, 0.161, None),
        (1.623, 0.075, 1.60342),
        (-1.38, d8, None),
        (1.653, 0.069, 1.63854),
        (-2.077, d10, None),  # 10
        (-0.806, 0.034, 1.84666),
        (-1.103, 0.294, None),
        (-14.473, 0.037, 1.80518),
        (1.709, 0.019, None),
        (4.925, 0.076, 1.58913),  # 15
        (-1.184, 0.002, None),
        (7.027, 0.062, 1.62041),
        (-1.8, d18, None),
        (1.37, 0.132, 1.51633),
        (INF, 0.113, None),  # 20
        (INF, 0.023, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5867326A/table-i")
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
out["f_group1"] = focal_length(build(table[0:8]))
out["f_group2"] = focal_length(build(table[8:10]))
out["f_group3"] = focal_length(build(table[10:18]))
out["f_group4"] = focal_length(build(table[18:20]))
print(json.dumps(out))
