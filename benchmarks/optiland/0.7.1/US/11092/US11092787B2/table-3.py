"""Miniature camera lens, 7 elements, 1.24 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.12985, -0.0487138, 0.00113319, 0.000452245, -2.85419e-05),
    4: (-0.923734, -0.0460091, -0.015126, 0.0025106, 0.00037655),
    7: (-1.331911, -0.0362233, -0.11711, 0.253705, -0.598218),
    8: (0.702326, 0.0278226, 0.0357437, -0.178962, 0.131552),
    9: (-2.819068, 0.0661356, -0.0197971, -0.318434, 0.283804),
    10: (99.0, 0.0693533, 0.0422977, -0.0651776, 0.0277398),
    11: (-5.98309, 0.0102144, -0.0018351, -0.00282294, -0.00199358),
    12: (-8.16223, 0.00587977, -0.00344574, -0.00221578, -0.00123698),
    13: (-6.295668, -0.0755875, -0.00365516, 0.000537093, 0.000246945),
    14: (-3.5498, -0.0725461, 0.00750126, -0.00287088, 0.000545493),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.998, 0.7, 1.72916),  # 1
    (2.7, 1.056, None),
    (1.73954, 0.4, 1.5441),
    (0.86475, 1.694, None),
    (3.254, 1.15, 1.834805),  # 5
    (-11.688, 0.707, None),
    (2.56014, 0.924, 1.5441),
    (-1.31817, 0.061, None),
    (-1.16987, 0.4, 1.651),
    (-178.69605, 0.042, None),  # 10
    (1.68516, 0.571, 1.5441),
    (2.69636, 0.158, None),
    (1.58078, 0.564, 1.5441),
    (2.113, 0.5, None),
    (INF, 0.11, 1.516798),  # 15
    (INF, 0.346961, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11092787B2/table-3")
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
