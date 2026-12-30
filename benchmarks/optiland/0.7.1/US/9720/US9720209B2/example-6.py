"""Camera lens, 9 elements, 8.119 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.41  # no value depends on it

ROWS = [  # radius, thickness, index
    (31.69961, 3.701, 1.51633),  # 1
    (-691.64231, 0.785, None),
    (12.46968, 2.95, 1.7725),
    (6.16213, 3.106, None),
    (INF, 2.206, 1.51742),  # 5
    (-19.81483, 0.82, None),
    (-10.37194, 0.9, 1.52249),
    (7.86724, 3.108, None),
    (14.34888, 4.35, 1.801),
    (-24.17972, 2.309, None),  # 10
    (INF, 2.01, None),
    (-218.56585, 0.7, 1.92286),
    (13.93691, 0.45, None),
    (74.04006, 2.6, 1.71299),
    (-13.09259, 0.1, None),  # 15
    (11.82093, 0.71, 1.7495),
    (7.82369, 5.268, 1.71299),
    (-35.8655, 2.0, None),
    (INF, 0.8, 1.51633),
    (INF, 7.338399, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9720209B2/example-6")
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
