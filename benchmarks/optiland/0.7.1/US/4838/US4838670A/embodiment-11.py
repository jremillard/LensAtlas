"""Projection television lens, 5 lenses, F/1.04, f = 86.5 mm. Optiland 0.7.1.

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
DISTANCE = 814.31  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.463767, -2.67692e-07, 4.50497e-11, 5.99154e-14, -2.75249e-17),
    2: (47.9187, 2.99893e-07, 3.49031e-11, 8.65005e-14, -8.97924e-17),
    3: (41.1344, -1.9593e-06, -2.12492e-10, -2.53631e-13, 1.4568e-16),
    4: (-18.6096, -4.59015e-07, -1.94166e-10, 1.36104e-13, 1.00494e-16),
    7: (129.513, -2.21395e-07, -3.6665e-10, -1.85503e-14, -2.76734e-17),
    8: (67.759, -1.7917e-07, -3.79628e-10, -4.20785e-14, -3.71271e-18),
    9: (-3.59387, -7.76101e-06, 4.16389e-09, -2.07487e-12, 3.52266e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (61.0, 17.0, 1.49425),  # 1
    (419.078, 19.13, None),
    (-344.842, 3.5, 1.5713),
    (170.927, 7.31, None),
    (120.221, 25.0, 1.59162),  # 5
    (-75.663, 5.0, None),
    (-523.579, 8.0, 1.49425),
    (-399.262, 41.61, None),
    (-31.716, 3.5, 1.49425),
    (-50.0, 6.02, 1.44566),  # 10
    (INF, 10.3, 1.5423),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838670A/embodiment-11")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
