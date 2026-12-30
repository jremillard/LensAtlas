"""Projection lens, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.0, 0.0520081, -0.00187581, -6.65711e-05, -0.000144665, 2.4492e-05, -3.4268e-06, 1.62289e-06, -3.39722e-07, 2.86882e-08, -8.35394e-10),
    2: (-1.0, 0.0190144, 0.0135013, -0.0019454, -0.000151362, 5.80872e-06, 1.41757e-06, 8.03928e-07, -1.62478e-07, 1.22725e-08, -3.34799e-10),
    5: (0.0, 0.0, 0.007034, 0.0, 0.0109608, 0.0, -0.00668518, 0.0, 0.00152312, 0.0, 0.0),
    6: (0.0, 0.0, 0.0350423, 0.0, -0.000410959, 0.0, 0.00642895, 0.0, -0.000826772, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.621, 1.57, 1.491),  # 1
    (-5.413, 2.5, None),
    (-37.638, 0.41, 1.7292),
    (2.777, 7.19, None),
    (7.51, 1.95, 1.6318),  # 5
    (13.669, 1.69, None),
    (44.503, 1.25, 1.497),
    (-2.579, 0.1, None),
    (8.792, 0.29, 1.9037),
    (2.667, 1.56, 1.4388),  # 10
    (-4.141, 4.61, None),
    (INF, 0.31, 1.4875),
    (INF, -0.000693959, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8320048B2/example-2")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
