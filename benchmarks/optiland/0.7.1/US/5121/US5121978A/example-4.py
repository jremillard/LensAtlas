"""Telephoto lens, 12 elements, 300 mm, f/4.5. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (143.171, 9.3, 1.497),  # 1
    (-294.215, 0.3, None),
    (54.539, 12.96, 1.43387),
    (854.847, 1.18, None),
    (-2403.32, 3.7, 1.834),  # 5
    (126.233, 33.28, None),
    (115.068, 6.74, 1.80518),
    (-81.765, 2.8, 1.72),
    (44.52, 4.55, None),
    (-3516.11, 2.2, 1.7725),  # 10
    (89.638, 4.0, None),
    (89.93, 6.3, 1.48749),
    (-136.181, 0.1, None),
    (53.595, 8.68, 1.589),
    (-78.856, 2.2, 1.80518),  # 15
    (439.762, 7.51, None),
    (866.748, 3.4, 1.56732),
    (-72.819, 6.5, None),
    (-63.64, 2.1, 1.7725),
    (59.96, 24.5, None),  # 20
    (69.898, 3.5, 1.72825),
    (160.599, 85.198045, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5121978A/example-4")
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
