"""Zoom projection lens, 11 elements, 21.2 to 25.39 mm, f/2.38 to 2.67. Optiland 0.7.1.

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

POSITIONS = {  # d10, d22, d24
    1: (7.99, 33.0, 0.449335),
    2: (1.99, 37.65, 0.354747),
}


def rows(d10, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (57.945, 3.97, 1.7725),  # 1
        (365.321, 0.2, None),
        (40.96, 1.6, 1.834),
        (14.89, 6.04, None),
        (-79.416, 1.26, 1.713),  # 5
        (24.955, 4.69, None),
        (29.843, 6.22, 1.80518),
        (-51.579, 0.35, None),
        (-40.481, 1.26, 1.7552),
        (143.804, d10, None),  # 10
        (169.932, 2.8, 1.8061),
        (-55.267, 0.77, None),
        (36.061, 3.24, 1.56883),
        (-97.685, 0.58, None),
        (-41.961, 1.2, 1.84666),  # 15
        (-152.983, 12.59, None),
        (-70.177, 2.1, 1.80518),
        (39.554, 0.66, None),
        (222.909, 2.7, 1.713),
        (-33.043, 0.2, None),  # 20
        (52.153, 2.64, 1.6968),
        (-52.153, d22, None),
        (INF, 3.0, 1.48749),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7733576B2/table-3")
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
