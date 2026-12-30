"""Zoom lens, 9 elements, 24.5 to 47 mm, f/3.65. Optiland 0.7.1.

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

POSITIONS = {  # d8, d17
    1: (26.357, 40.058576),
    2: (0.01, 59.822958),
}


def rows(d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (78.741, 4.311, 1.621),  # 1
        (423.928, 0.1, None),
        (74.864, 3.444, 1.804),
        (20.421, 8.562, None),
        (351.059, 2.5, 1.627),  # 5
        (26.808, 5.218, None),
        (29.438, 4.0, 1.762),
        (66.197, d8, None),
        (51.01, 15.146, 1.599),
        (-19.747, 2.1, 1.79),  # 10
        (-41.271, 2.0, None),
        (18.823, 3.5, 1.603),
        (123.648, 1.062, None),
        (-105.973, 5.319, 1.798),
        (19.915, 2.213, None),  # 15
        (-482.108, 2.193, 1.844),
        (-30.111, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4159165A/table-ii")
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
