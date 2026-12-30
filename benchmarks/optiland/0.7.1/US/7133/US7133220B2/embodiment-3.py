"""Reproduction lens, 5 elements, 81.503 mm, f/4.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.47345, 2.37697e-06, 5.34943e-09, -1.17279e-11, 2.60656e-14),
    6: (-11.0046, -8.6349e-07, -1.47483e-08, 1.29599e-10, -5.45254e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.142, 6.34, 1.79331),  # 1
    (70.027, 0.1, None),
    (50.803, 2.07, 1.64997),
    (15.872, 13.179, None),
    (INF, 5.919, None),  # 5
    (115.786, 6.18, 1.81387),
    (-16.873, 9.346, 1.65222),
    (67.873, 3.927, None),
    (-104.08, 4.959, 1.71615),
    (-52.467, 72.725872, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7133220B2/embodiment-3")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
