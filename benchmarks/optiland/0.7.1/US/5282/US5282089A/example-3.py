"""Zoom lens, 13 elements, 5.97 to 56.3 mm, f/1.2 to 1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d11, d13, d29
    1: (1.04, 19.91, 6.41, 4.9),
    2: (21.42, 5.15, 0.8, 4.9),
}


def rows(d5, d11, d13, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (58.714, 1.5, 1.80518),  # 1
        (31.885, 8.33, 1.62299),
        (-561.306, 0.1, None),
        (27.06, 4.71, 1.713),
        (70.565, d5, None),  # 5
        (56.91, 1.2, 1.804),
        (7.862, 4.14, None),
        (-19.904, 1.2, 1.7725),
        (56.474, 0.1, None),
        (19.708, 1.85, 1.84666),  # 10
        (147.316, d11, None),
        (-22.49, 1.2, 1.6968),
        (-8188.535, d13, None),
        (INF, 0.5, 1.51633),
        (INF, 3.8, None),  # 15
        (57.932, 4.7, 1.6968),
        (-19.997, 0.1, None),
        (25.08, 4.01, 1.53172),
        (-34.292, 0.96, None),
        (-19.041, 1.2, 1.84666),  # 20
        (512.251, 0.1, None),
        (11.544, 4.01, 1.48749),
        (34.25, 6.13, None),
        (12.509, 1.2, 1.6968),
        (6.594, 1.4, None),  # 25
        (10.893, 3.1, 1.48749),
        (-22.129, 1.0, None),
        (INF, 4.7, 1.49782),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5282089A/example-3")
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
