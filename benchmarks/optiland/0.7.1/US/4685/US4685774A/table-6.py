"""Projection lens for a television tube, 78.26 mm, F/1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.275e-07, -7.562e-10, 3.016e-13, 2.747e-17, -9.126e-20, -6.548e-23),
    2: (0.0, 5.259e-07, -7.944e-11, 2.725e-13, 2.377e-16, -7.377e-20, -4.335e-23),
    3: (-1.0, -4.787e-07, 8.75e-11, 6.063e-14, 2.88e-18, -2.519e-21, 1.101e-24),
    4: (-1.0, -3.346e-07, -1.26e-10, -5.56e-14, 9.904e-18, 1.253e-20, -1.543e-25),
    5: (0.01, 1.236e-06, -4.714e-10, -9.912e-13, 3.271e-16, 5.399e-19, -3.744e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.25, 8.0, 1.491),  # 1
    (126.142, 19.841, None),
    (106.127, 29.0, 1.491),
    (-62.052, 40.517, None),
    (-38.078, 5.0, 1.586),  # 5
    (-46.433, 3.0, None),
    (-44.0, 6.0, 1.526),
    (-50.0, 7.0, 1.46),
    (INF, 6.0, 1.526),
    (INF, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4685774A/table-6")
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
