"""Zoom lens, 12 elements, 8.24 to 46.56 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d11, d13, d28
    1: (0.8, 19.49, 4.44, 6.5),
    2: (17.27, 2.07, 5.4, 6.5),
    3: (21.18, 2.8, 0.75, 6.5),
}


def rows(d5, d11, d13, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (50.496, 1.5, 1.80518),  # 1
        (28.029, 7.77, 1.60311),
        (271.301, 0.1, None),
        (28.624, 5.15, 1.6968),
        (85.195, d5, None),  # 5
        (31.481, 1.0, 1.7725),
        (7.72, 4.43, None),
        (-23.298, 1.0, 1.7725),
        (30.825, 0.1, None),
        (17.222, 2.33, 1.84666),  # 10
        (-3883.82, d11, None),
        (-21.42, 1.0, 1.76182),
        (-69.988, d13, None),
        (INF, 0.5, 1.51633),
        (INF, 0.4, None),  # 15
        (INF, 1.0, None),
        (43.079, 3.45, 1.7725),
        (-23.369, 0.1, None),
        (13.639, 3.23, 1.6968),
        (120.812, 0.93, None),  # 20
        (-39.961, 1.0, 1.80518),
        (43.056, 7.73, None),
        (15.111, 1.0, 1.80518),
        (8.249, 0.53, None),
        (11.625, 2.32, 1.6968),  # 25
        (-66.441, 0.5, None),
        (INF, 4.7, 1.49782),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5221995A/example-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
