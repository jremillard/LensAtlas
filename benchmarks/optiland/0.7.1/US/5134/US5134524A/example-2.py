"""Zoom lens, 12 elements, 1 to 5.63 mm, f/1.85 to 2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d25
    1: (0.24, 1.27, 0.26, 0.74, 0.88592),
    2: (2.25, 0.15, 0.59, 0.51, 1.128009),
    3: (3.44, 0.14, 0.15, 0.86, 0.76533),
}


def rows(d5, d10, d11, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (10.3421, 0.1413, 1.80518),  # 1
        (3.9992, 0.5109, 1.51633),
        (-15.7603, 0.0217, None),
        (3.6596, 0.3696, 1.65844),
        (18.5189, d5, None),  # 5
        (8.9176, 0.087, 1.834),
        (0.8316, 0.2174, None),
        (-0.9693, 0.087, 1.51742),
        (1.3094, 0.25, 1.84666),
        (-4.3621, d10, None),  # 10
        (INF, d11, None),
        (3.8602, 0.3152, 1.6968),
        (-2.0725, 0.087, None),
        (-1.3745, 0.087, 1.80518),
        (-2.7142, 0.0163, None),  # 15
        (1.4873, 0.2065, 1.51633),
        (2.6167, d17, None),
        (3.5822, 0.087, 1.84666),
        (1.6018, 0.1304, None),
        (7.4759, 0.2717, 1.62299),  # 20
        (-2.1362, 0.0163, None),
        (1.8207, 0.2609, 1.51633),
        (INF, 0.5435, None),
        (INF, 0.6522, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-2")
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
