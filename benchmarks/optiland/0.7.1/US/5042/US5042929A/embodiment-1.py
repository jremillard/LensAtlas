"""Projection lens for a liquid crystal light valve, 54.3 mm, F/2.4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-650.095, -7.32271e-07, 7.32634e-11, -6.83865e-14, -2.26308e-19),
    14: (11.3124, -1.74325e-06, -1.24408e-09, -1.89063e-13, 1.87837e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (93.372, 6.5, 1.7293),  # 1
    (368.524, 0.3, None),
    (66.827, 3.0, 1.51815),
    (22.274, 35.0, None),
    (43.546, 12.0, 1.69644),  # 5
    (-43.546, 2.92, None),
    (-34.786, 3.0, 1.69389),
    (47.625, 5.7, None),
    (-95.347, 6.5, 1.62542),
    (-36.347, 0.3, None),  # 10
    (464.326, 7.5, 1.68066),
    (-69.785, 51.9, None),
    (333.333, 9.8, 1.49373),
    (163.934, 4.5, None),
    (INF, 1.8, 1.5),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5042929A/embodiment-1")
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
