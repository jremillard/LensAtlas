"""Telephoto lens, 10 elements, 195 mm, f/1.85. Optiland 0.7.1.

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
    (91.47, 19.0, 1.43387),  # 1
    (1341.81, 0.3, None),
    (112.65, 14.0, 1.43387),
    (1069.51, 0.3, None),
    (76.05, 13.5, 1.497),  # 5
    (336.53, 3.3, None),
    (21408.78, 5.0, 1.72047),
    (97.23, 7.0, None),
    (41.56, 5.0, 1.55963),
    (33.47, 18.0, None),  # 10
    (-688.87, 7.0, 1.80518),
    (-96.14, 3.0, 1.6134),
    (58.8, 24.7, None),
    (-38.22, 2.5, 1.57041),
    (-572.13, 8.0, 1.618),  # 15
    (-46.35, 0.15, None),
    (111.62, 7.0, 1.618),
    (-194.22, 70.458269, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4852984A/example-13")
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
