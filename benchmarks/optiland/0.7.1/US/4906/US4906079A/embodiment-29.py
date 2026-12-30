"""Zoom lens, 11 elements, 9 to 27 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.45  # no value depends on it

POSITIONS = {  # d6, d10, d12, d31
    1: (0.719, 0.8, 15.081, 1.016207),
    2: (7.961, 1.717, 6.923, 1.016023),
    3: (13.642, 0.8, 2.158, 1.016139),
}


def rows(d6, d10, d12, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (56.5996, 1.2, 1.84666),  # 1
        (31.9263, 0.14, None),
        (33.1041, 4.5, 1.6968),
        (680.2278, 0.15, None),
        (28.6763, 3.6, 1.6968),  # 5
        (140.14, d6, None),
        (42.008, 0.9, 1.6968),
        (8.9088, 4.0, None),
        (-13.2258, 0.9, 1.6968),
        (41.2699, d10, None),  # 10
        (21.3044, 2.2, 1.84666),
        (-591.7647, d12, None),
        (INF, 3.5, None),
        (18.6173, 7.3195, 1.834),
        (-58.9205, 0.6, None),  # 15
        (-14.3913, 1.0, 1.84666),
        (-183.9003, 2.8441, None),
        (293.7792, 1.0, 1.84666),
        (23.4601, 0.5, None),
        (61.8945, 3.8, 1.6968),  # 20
        (-17.4002, 0.15, None),
        (23.6654, 4.2, 1.6968),
        (-39.1894, 5.0, None),
        (INF, 7.9, 1.51633),
        (INF, 5.1, 1.54771),  # 25
        (INF, 1.2, 1.51633),
        (INF, 0.9, None),
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),
        (INF, 0.6, 1.48749),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-29")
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
