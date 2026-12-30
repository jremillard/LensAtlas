"""Zoom lens, 13 elements, 1 to 5.7 mm, f/2 to 2.3. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d12, d27
    1: (0.16, 2.03, 0.18, 0.707781),
    2: (1.32, 0.63, 0.42, 0.71962),
    3: (1.94, 0.29, 0.14, 0.716101),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (12.783, 0.139, 1.80518),  # 1
        (3.398, 0.597, 1.62299),
        (-8.323, 0.027, None),
        (2.444, 0.375, 1.6968),
        (6.501, d5, None),  # 5
        (5.728, 0.111, 1.7725),
        (1.05, 0.271, None),
        (-1.301, 0.097, 1.7725),
        (1.302, 0.291, 1.80518),
        (-7.266, d10, None),  # 10
        (-2.342, 0.111, 1.6968),
        (-182.651, d12, None),
        (5.105, 0.319, 1.6968),
        (-2.243, 0.458, None),
        (INF, 0.305, None),  # 15
        (3.732, 0.319, 1.51742),
        (-7.501, 0.187, None),
        (-1.324, 0.111, 1.80518),
        (-2.072, 0.02, None),
        (1.592, 0.403, 1.58913),  # 20
        (-14.002, 0.404, None),
        (3.594, 0.111, 1.80518),
        (1.043, 0.101, None),
        (2.245, 0.347, 1.56732),
        (-2.247, 0.75, None),  # 25
        (INF, 0.639, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5146366A/example-1")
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
