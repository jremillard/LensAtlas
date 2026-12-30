"""Eyepiece, 6 elements, 20.56 mm, f/3.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (2.348008, -2.909788e-06, 1.792951e-07, -6.443225e-12, -1.759522e-12),
    6: (-103403.0, -1.853932e-05, 5.253922e-08, 2.677245e-10, -1.376774e-12),
    7: (270.7032, 8.009155e-05, 1.285392e-07, -1.897323e-09, 2.457604e-12),
    8: (-0.9728348, 0.0001226507, 2.40981e-08, -1.445618e-09, 1.652577e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 9.979119, None),  # 1
    (-152.34, 1.186106, 1.80518),
    (-169.6303, 5.560299, 1.883),
    (-25.68688, 0.2991265, None),
    (-69.80249, 1.216904, 1.84666),  # 5
    (-924.489, 0.299825, None),
    (384.7175, 1.199294, 1.78831),
    (-54.64118, 0.2981032, None),
    (28.77296, 15.89697, 1.883),
    (-44.5963, 1.253455, 1.9525),  # 10
    (25.10315, 8.052665, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5926321A/table-2")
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
