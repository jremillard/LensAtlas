"""Document scanner lens, 6 elements, 27 mm, f/4.5, 0.111 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 267.92  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-0.0487, -0.0001779, 6.039e-05, 7.14e-06, -5.379e-07, -1.18e-07, -1.993e-09, 1.224e-09, -4.427e-11),
    2: (-0.0001, -0.0003137, 0.0001885, 2.556e-06, -1.013e-08, 4.292e-08, -2.05e-08, -5.041e-09, 1.053e-09),
    7: (-2.0, 0.0003122, -0.0003263, 0.0001117, 1.984e-05, -1.256e-06, -2.637e-06, -8.595e-07, 3.413e-07),
    8: (-2.0, 0.0002075, -0.0002596, 5.192e-05, 1.587e-06, -1.203e-06, -3.39e-07, -3.308e-08, 2.713e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.68, 1.97, 1.58364),  # 1
    (10.15, 1.6, None),
    (12.62, 4.02, 1.83481),
    (-91.82, 0.86, 1.69895),
    (10.24, 2.85, None),  # 5
    (INF, 0.0, None),
    (14.02, 2.26, 1.53112),
    (23.67, 1.18, None),
    (48.77, 7.56, 1.83481),
    (-12.47, 2.63, None),  # 10
    (-8.45, 1.07, 1.68893),
    (-42.83, 15.92261, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7995291B2/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
