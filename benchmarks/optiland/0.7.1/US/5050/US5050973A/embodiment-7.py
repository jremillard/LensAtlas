"""Copying lens, 1:1, 150 mm, F/7, four lenses with aspheres. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -8.7454e-08, 1.7016e-10, 2.7351e-11, -1.6079e-13, 9.3704e-16, -2.2208e-18),
    2: (0.0, -2.1518e-07, -1.2514e-10, 1.1352e-11, -5.6121e-14, -6.7068e-17, 0.0),
    3: (0.0, 2.5249e-07, -7.0953e-10, -8.433e-12, 7.5238e-14, 0.0, 0.0),
    4: (0.0, -8.8133e-08, 5.3568e-10, 1.3181e-11, 1.3875e-13, 7.4276e-16, 0.0),
    6: (0.0, 8.8133e-08, -5.3568e-10, -1.3181e-11, -1.3875e-13, -7.4276e-16, 0.0),
    7: (0.0, -2.5249e-07, 7.0953e-10, 8.4003e-12, -7.5238e-14, 0.0, 0.0),
    8: (0.0, 2.1518e-07, 1.2514e-10, -1.1352e-11, 5.6121e-14, 6.7068e-17, 0.0),
    9: (0.0, 8.7454e-08, -1.7016e-10, -2.7351e-11, 1.6079e-13, -9.3704e-16, 2.2208e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (31.381, 4.22, 1.6935),  # 1
    (60.36, 0.15, None),
    (31.071, 3.21, 1.7569),
    (21.975, 5.99, None),
    (INF, 5.99, None),  # 5
    (-21.975, 3.21, 1.7569),
    (-31.071, 0.15, None),
    (-60.36, 4.22, 1.6935),
    (-31.381, 287.245, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5050973A/embodiment-7")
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
