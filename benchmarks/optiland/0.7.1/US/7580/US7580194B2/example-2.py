"""Zoom projection lens, 9 elements, 19.85 to 23.78 mm, f/2.6 to 2.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.99  # no value depends on it

POSITIONS = {  # d8, d19, d22
    1: (11.5163, 22.65, 0.07445002),
    2: (3.8665, 25.6352, 0.06015353),
}


def rows(d8, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (59.616, 3.729, 1.7443),  # 1
        (193.967, 0.15, None),
        (50.663, 1.5, 1.5341),
        (15.025, 8.959, None),
        (-95.706, 1.5, 1.5255),  # 5
        (25.238, 5.165, None),
        (24.634, 3.171, 1.6204),
        (46.23, d8, None),
        (60.737, 3.378, 1.6204),
        (-70.331, 0.15, None),  # 10
        (20.058, 3.373, 1.6204),
        (68.583, 7.618, None),
        (INF, 1.043, None),
        (-23.911, 2.13, 1.7552),
        (26.524, 0.731, None),  # 15
        (-241.965, 4.271, 1.6814),
        (-20.977, 0.15, None),
        (32.984, 2.915, 1.6332),
        (-49.181, d19, None),
        (INF, 1.05, 1.5069),  # 20
        (INF, 1.85, None),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US7580194B2/example-2")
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
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_1_8"] = focal_length(build(table[0:8]))
out["f_9_19"] = focal_length(build(table[8:19]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
