"""Zoom lens, 15 elements, 80 to 200 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d7, d12, d17, d26
    1: (1.82, 35.37, 18.02, 45.279617),
    2: (42.92, 4.59, 7.7, 45.28228),
}


def rows(d7, d12, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (81.08, 10.8, 1.48749),  # 1
        (284.463, 0.8, None),
        (74.951, 3.8, 1.72825),
        (57.834, 26.63, None),
        (107.346, 9.16, 1.72916),  # 5
        (-253.662, 3.3, 1.80518),
        (1940.187, d7, None),
        (-799.043, 2.0, 1.7725),
        (48.16, 6.9, None),
        (-53.74, 2.0, 1.6968),  # 10
        (51.774, 6.0, 1.84666),
        (-677.348, d12, None),
        (274.988, 4.1, 1.48749),
        (-129.74, 0.3, None),
        (372.919, 7.8, 1.48749),  # 15
        (-45.129, 2.2, 1.72047),
        (-94.598, d17, None),
        (44.004, 8.8, 1.48749),
        (-166.83, 2.2, 1.76182),
        (539.415, 48.05, None),  # 20
        (78.676, 5.0, 1.67),
        (-210.321, 5.29, None),
        (-38.285, 2.1, 1.7725),
        (60.867, 0.2, None),
        (55.728, 6.54, 1.804),  # 25
        (-142.538, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448412A/example-1")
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
