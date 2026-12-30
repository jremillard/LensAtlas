"""Camera lens, 11 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (90.01, 8.7, 1.60311),  # 1
    (2578.31, 0.16, None),
    (60.23, 8.8, 1.6968),
    (152.46, 0.16, None),
    (40.7, 9.78, 1.72),  # 5
    (92.95, 1.09, None),
    (120.41, 1.63, 1.76182),
    (28.59, 9.24, None),
    (102.31, 1.63, 1.6228),
    (39.61, 6.52, None),  # 10
    (-97.19, 1.63, 1.62374),
    (108.69, 5.43, 1.7552),
    (-445.2, 18.59, None),
    (-36.34, 2.17, 1.72825),
    (-326.06, 6.52, 1.7725),  # 15
    (-51.63, 0.22, None),
    (-145.51, 4.54, 1.7859),
    (-60.93, 0.22, None),
    (63.21, 6.07, 1.6968),
    (2004.59, 42.221843, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4852984A/example-3")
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
