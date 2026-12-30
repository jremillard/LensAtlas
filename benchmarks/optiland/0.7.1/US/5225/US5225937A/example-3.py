"""Zoom lens, 14 elements, 1 to 7.5 mm, f/2.07 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.11, 2.3, 0.18, 0.660681),
    2: (1.29, 0.76, 0.55, 0.661336),
    3: (2.1, 0.39, 0.12, 0.638217),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (8.204, 0.1582, 1.80518),  # 1
        (3.206, 0.7006, 1.51633),
        (-7.385, 0.0226, None),
        (2.648, 0.3729, 1.6968),
        (8.786, d5, None),  # 5
        (6.232, 0.0791, 1.7725),
        (1.062, 0.3367, None),
        (-1.283, 0.0791, 1.6968),
        (1.283, 0.3051, 1.84666),
        (19.406, d10, None),  # 10
        (-2.432, 0.0904, 1.6968),
        (-17.832, d12, None),
        (6.246, 0.3277, 1.65844),
        (-2.291, 0.1695, None),
        (INF, 0.226, None),  # 15
        (3.439, 0.3164, 1.62374),
        (-4.698, 0.0979, None),
        (-2.106, 0.1017, 1.84666),
        (-31.449, 0.0169, None),
        (2.521, 0.2938, 1.63854),  # 20
        (-7.659, 1.5106, None),
        (45.911, 0.0791, 1.834),
        (1.316, 0.089, None),
        (4.423, 0.2147, 1.51633),
        (-2.99, 0.0169, None),  # 25
        (1.357, 0.3051, 1.57099),
        (-81.822, 0.565, None),
        (INF, 0.678, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5225937A/example-3")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
