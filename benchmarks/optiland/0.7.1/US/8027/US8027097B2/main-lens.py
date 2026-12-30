"""Telephoto lens, 14 elements, 299.99 mm, f/2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (149.921, 17.0, 1.497),  # 1
    (-287.346, 0.15, None),
    (107.686, 12.0, 1.43387),
    (948.608, 4.36, None),
    (-337.599, 4.5, 1.7725),  # 5
    (151.227, 14.92, None),
    (82.152, 15.0, 1.497),
    (9334.428, 0.15, None),
    (52.124, 5.0, 1.58144),
    (43.474, 34.0, None),  # 10
    (214.749, 3.99, 1.84666),
    (-590.486, 0.58, None),
    (-509.687, 2.2, 1.883),
    (70.924, 22.54, None),
    (INF, 7.64, None),  # 15
    (139.913, 1.8, 1.84666),
    (40.306, 8.7, 1.816),
    (-250.105, 1.0, None),
    (63.188, 5.0, 1.84666),
    (-180.442, 1.7, 1.755),  # 20
    (35.743, 5.52, None),
    (-93.126, 1.65, 1.83481),
    (83.876, 2.5, None),
    (106.897, 4.7, 1.72916),
    (-211.862, 2.64, None),  # 25
    (54.058, 6.0, 1.48749),
    (259.048, 10.0, None),
    (INF, 2.0, 1.51633),
    (INF, 69.55, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8027097B2/main-lens")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
