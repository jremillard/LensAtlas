"""Zoom lens, 14 elements, 17.55 to 53.4 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.88  # no value depends on it

POSITIONS = {  # d2, d5, d12, d18, d25
    1: (25.0812, 39.3545, 1.35, 20.5469, 39.81891),
    2: (23.1495, 13.1373, 12.9582, 14.9847, 44.52157),
    3: (20.0828, 1.75, 27.6481, 6.9399, 52.92712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 4.2838e-06, -7.5649e-10, 1.1587e-11, -1.7728e-14, 9.5593e-18),
    6: (0.0, -1.8901e-06, -8.1845e-10, 3.9874e-12, 0.0, 0.0),
    11: (0.0, 1.2385e-06, 5.6763e-10, -1.0883e-12, -7.5916e-16, 0.0),
}  # fmt: skip


def rows(d2, d5, d12, d18, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (67.6513, 2.5, 1.7432),  # 1
        (23.6527, d2, None),
        (-49.9444, 1.3, 1.56907),
        (113.1596, 2.9289, 1.80518),
        (-830.9597, d5, None),  # 5
        (104.5105, 3.7346, 1.6779),
        (-114.5393, 0.1, None),
        (189.2979, 1.0, 1.84666),
        (35.3862, 5.0695, 1.618),
        (-176.5596, 4.9882, None),  # 10
        (56.691, 5.002, 1.7859),
        (-234.1086, d12, None),
        (INF, 1.2, None),
        (172.3609, 3.7322, 1.84666),
        (-28.5367, 1.0, 1.804),  # 15
        (86.6859, 1.9, None),
        (-39.2371, 1.0, 1.804),
        (112.6098, d18, None),
        (-133.1178, 3.3252, 1.49782),
        (-28.5516, 0.1567, None),  # 20
        (211.5776, 2.3737, 1.618),
        (-75.1409, 0.1, None),
        (51.6235, 4.8972, 1.49782),
        (-34.3849, 1.0, 1.84666),
        (-427.3116, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7126759B2/example-11")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
