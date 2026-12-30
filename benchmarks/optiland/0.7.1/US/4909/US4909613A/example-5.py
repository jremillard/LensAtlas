"""Zoom lens, 10 elements, 36 to 102 mm, f/3.5 to 9.92. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d18
    1: (4.258, 12.176, 0.752959),
    2: (4.404, 4.952, 22.085427),
    3: (3.998, 0.797, 57.233461),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.84868e-06, -7.19719e-08, 1.26272e-09),
    5: (0.0, -1.42765e-06, -6.50791e-08, -2.75008e-09),
    11: (0.0, 1.50258e-05, 9.85356e-08, -4.51324e-09),
}  # fmt: skip


def rows(d4, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (28.226, 2.22, 1.80518),  # 1
        (59.249, 3.14, None),
        (-30.273, 3.82, 1.835),
        (223.875, d4, None),
        (32.631, 2.5, 1.58913),  # 5
        (-16.103, 1.0, 1.834),
        (-98.744, 0.3, None),
        (29.645, 0.94, 1.8503),
        (17.42, 0.3, None),
        (20.928, 3.0, 1.64),  # 10
        (-22.16, d11, None),
        (-105.309, 3.58, 1.5927),
        (-22.641, 2.53, None),
        (-25.053, 1.15, 1.7725),
        (108.632, 5.9, None),  # 15
        (-14.919, 1.6, 1.7725),
        (-1467.144, 4.5, 1.84666),
        (-39.513, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4909613A/example-5")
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
