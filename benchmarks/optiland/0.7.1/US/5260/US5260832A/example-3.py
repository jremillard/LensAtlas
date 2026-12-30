"""Lithography lens for 436 nm, NA 0.1, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.436  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (292.62, 18.811, 1.57082),  # 1
    (-159.166, 15.0, 1.62364),
    (-1869.713, 1.25, None),
    (114.734, 15.0, 1.62364),
    (81.531, 19.319, None),  # 5
    (-89.379, 28.913, 1.61529),
    (-87.779, 14.214, None),
    (-79.176, 15.0, 1.59953),
    (-87.304, 21.379, 1.52613),
    (-150.014, 33.438, None),  # 10
    (712.082, 24.95, 1.63619),
    (-289.529, 1.946, None),
    (321.409, 31.266, 1.61529),
    (-318.064, 26.097, None),
    (194.5, 39.408, 1.52613),  # 15
    (-161.67, 15.251, 1.66362),
    (133.903, 131.31, None),
    (-113.561, 15.0, 1.58406),
    (-175.912, 35.716, None),
    (-122.171, 15.0, 1.71221),  # 20
    (-232.823, 42.036, None),
    (778.47, 31.449, 1.54529),
    (-356.749, 1.25, None),
    (1086.864, 27.302, 1.71221),
    (-450.133, 1.25, None),  # 25
    (489.065, 30.751, 1.71221),
    (-488.224, 4.415, None),
    (-402.456, 15.0, 1.52613),
    (486.544, 19.965, None),
    (-461.652, 12.5, 1.52613),  # 30
    (INF, 15.0, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260832A/example-3")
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
