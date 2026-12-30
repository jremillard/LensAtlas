"""Zoom lens, 8 elements, 5.43 to 15.8 mm, f/2.7116 to 4.5293. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.27  # no value depends on it

POSITIONS = {  # d7, d10, d15, d17, d19
    1: (13.12435, 0.8188, 0.6, 1.4, 2.71758),
    2: (4.47821, 1.71785, 2.00387, 8.20925, 2.25155),
    3: (0.5, 0.5, 4.09707, 11.9374, 1.62627),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00021855, 3.4923e-07, 0.0, 0.0),
    9: (5.153, -0.0002434, -7.4872e-06, 2.0515e-07, -1.0188e-08),
    17: (-3.7152, 0.0012209, -1.7576e-05, 2.581e-06, -1.2193e-07),
    19: (1.4583, -0.00015578, -1.1072e-05, 5.6481e-07, -8.6742e-09),
}  # fmt: skip


def rows(d7, d10, d15, d17, d19):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (15.9959, 2.0, 1.84666),  # 1
        (17.9366, 0.8, None),
        (122.3665, 1.0, 1.72916),
        (6.15, 1.9, None),
        (INF, 4.1, 1.56883),  # 5
        (INF, 3.9, 1.56883),
        (INF, d7, None),
        (INF, 0.5928, None),
        (14.1418, 3.0, 1.8061),
        (-138.1914, d10, None),  # 10
        (9.2691, 3.2, 1.48749),
        (-18.4588, 1.0064, 1.84666),
        (7.4386, 0.5, None),
        (9.1725, 2.4, 1.80518),
        (-16.417, d15, None),  # 15
        (44.6119, 0.8, 1.84666),
        (8.9511, d17, None),
        (11.255, 2.6, 1.58913),
        (673.2282, d19, None),
        (INF, 1.5, 1.51633),  # 20
        (INF, 1.44, 1.54771),
        (INF, 0.8, None),
        (INF, 0.8, 1.51633),
        (INF, 1.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7872806B2/example-5")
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
