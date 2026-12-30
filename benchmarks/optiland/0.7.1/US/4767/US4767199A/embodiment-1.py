"""Projection lens for a television tube, 148.264 mm, F/1.1. Optiland 0.7.1.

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
DISTANCE = 1657.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.4213, -1.833e-08, 8.328e-12, -6.46e-16, 1.536e-19),
    13: (0.3146, -3.321e-08, 2.188e-12, 1.849e-15, -8.994e-20),
    14: (-0.3004, -1.432e-07, 3.929e-11, 6.206e-16, -2.109e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (170.31, 14.22, 1.6779),  # 1
    (981.29, 0.59, None),
    (93.32, 18.53, 1.6935),
    (259.13, 0.59, None),
    (275.33, 3.54, 1.54072),  # 5
    (61.51, 56.75, None),
    (-76.53, 3.95, 1.7552),
    (4872.8, 20.46, 1.6935),
    (-98.26, 0.28, None),
    (291.93, 18.39, 1.6935),  # 10
    (-215.9, 40.82, None),
    (264.48, 30.6, 1.49178),
    (-172.05, 44.1, None),
    (-80.05, 3.95, 1.49178),
    (INF, 16.92, 1.45),  # 15
    (INF, 11.62, 1.5),
    (-2350.0, 0.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767199A/embodiment-1")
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
print(json.dumps(out))
