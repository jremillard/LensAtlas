"""Zoom lens, 12 elements, 9.27 to 52.38 mm, f/1.5 to 2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d6, d11, d12, d19, d28
    1: (1.0, 19.278, 14.637, 10.124, 1.359827),
    2: (12.252, 8.026, 9.499, 15.262, 1.359685),
    3: (19.278, 1.0, 1.913, 22.849, 1.358479),
}


def rows(d6, d11, d12, d19, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (119.4754, 1.5, 1.84666),  # 1
        (43.2372, 0.4, None),
        (54.7653, 3.2, 1.60311),
        (-254.75, 0.2, None),
        (31.691, 3.4, 1.72),  # 5
        (297.4947, d6, None),
        (1667.8492, 0.9, 1.834),
        (12.9936, 2.65, None),
        (-20.7415, 0.8, 1.63854),
        (15.6937, 3.5, 1.84666),  # 10
        (-142.7071, d11, None),
        (INF, d12, None),
        (35.2771, 3.6, 1.70154),
        (-42.6217, 0.2, None),
        (20.2984, 3.2, 1.60311),  # 15
        (107.9479, 1.57, None),
        (-30.2741, 1.0, 1.84666),
        (18.2629, 5.8, 1.70154),
        (-28.3801, d19, None),
        (38.3921, 3.7, 1.762),  # 20
        (-15.061, 0.5, None),
        (-11.7076, 1.0, 1.801),
        (-166.6666, 1.0, None),
        (INF, 1.6, 1.51633),
        (INF, 4.4, 1.54771),  # 25
        (INF, 1.0, None),
        (INF, 0.6, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5119237A/embodiment-4")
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
