"""Miniature camera lens, 4 elements, 2.8 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.8248, -0.0024371, -0.031302, 0.4658, -3.6093, 10.166, -13.522, 6.6493),
    3: (48.5991, 0.0096619, -1.7812, 14.552, -68.614, 176.81, -236.53, 128.1),
    4: (96.3856, -0.22091, -0.15921, -2.199, 12.9, -34.628, 44.338, -20.629),
    5: (59.6649, -0.066381, -0.40008, -0.23453, 3.2551, -8.075, 9.0148, -3.6455),
    6: (-0.6995, 0.70116, -1.7113, 2.7923, -3.3593, 3.3215, -1.8483, 0.35374),
    7: (-2.4869, -0.13311, -0.21826, 0.70138, -1.4699, 1.9116, -1.164, 0.25946),
    8: (-0.6897, -0.25052, 0.15252, -0.067842, 0.020155, -0.0040278, 0.00049041, -2.7403e-05),
    9: (-7.0825, -0.022718, -0.011304, 0.014416, -0.0056724, 0.001007, -7.8007e-05, 1.62e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.1429, None),  # 1
    (1.6482, 0.4037, 1.53),
    (7.1473, 0.5321, None),
    (-7.9741, 0.2673, 1.53),
    (-11.9461, 0.3959, None),  # 5
    (-0.8009, 0.4202, 1.62),
    (-0.8451, 0.035, None),
    (1.4025, 0.8, 1.62),
    (1.2332, 0.4459, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.664, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11112589B2/table-16")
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
