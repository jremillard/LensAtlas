"""Zoom projection lens, 10 elements, 21.2 to 25.39 mm, f/2.41 to 2.67. Optiland 0.7.1.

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

POSITIONS = {  # d8, d20, d22
    1: (9.12, 33.0, 0.456575),
    2: (2.0, 37.54, 0.350644),
}


def rows(d8, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (151.19, 3.01, 1.7725),  # 1
        (-392.957, 0.45, None),
        (43.13, 1.6, 1.834),
        (16.59, 5.1, None),
        (-118.627, 1.26, 1.713),  # 5
        (24.954, 6.94, None),
        (35.081, 4.5, 1.80518),
        (148.963, d8, None),
        (83.681, 2.79, 1.8061),
        (-83.681, 4.14, None),  # 10
        (35.068, 3.15, 1.56883),
        (-126.972, 0.51, None),
        (-46.068, 1.06, 1.84666),
        (-278.791, 12.25, None),
        (-87.24, 0.99, 1.80518),  # 15
        (36.812, 0.66, None),
        (158.33, 2.75, 1.713),
        (-33.385, 0.2, None),
        (58.777, 2.49, 1.6968),
        (-58.777, d20, None),  # 20
        (INF, 3.0, 1.48749),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7733576B2/table-4")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
