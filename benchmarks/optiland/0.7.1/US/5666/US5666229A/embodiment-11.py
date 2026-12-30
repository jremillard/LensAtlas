"""Zoom lens, 10 elements, 38.619 to 109.945 mm, f/4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10, d13, d19
    1: (2.125, 4.375, 4.1434, 15.9476, 9.931692),
    2: (16.5725, 1.875, 6.6434, 1.5, 51.62792),
}


def rows(d3, d8, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (43.2237, 3.875, 1.5186),  # 1
        (-38.2584, 1.5, 1.86074),
        (-65.4191, d3, None),
        (-22.06, 1.25, 1.77279),
        (16.25, 0.875, None),  # 5
        (17.29, 1.875, 1.80518),
        (78.6427, 0.625, None),
        (INF, d8, None),
        (99.3991, 1.75, 1.56883),
        (-26.2202, d10, None),  # 10
        (56.0487, 3.846, 1.5186),
        (-10.7462, 1.5, 1.80518),
        (-18.9186, d13, None),
        (-56.7251, 2.875, 1.80518),
        (-23.4677, 2.354, None),  # 15
        (-26.0576, 1.375, 1.84042),
        (-47.4149, 2.675, None),
        (-18.3407, 1.5, 1.77279),
        (697.3458, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-11")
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
