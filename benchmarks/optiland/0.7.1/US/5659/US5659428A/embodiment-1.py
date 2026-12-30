"""Zoom lens, 4 elements, 39.1 to 102.1 mm, f/3.6 to 9.4. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8
    1: (16.559, 8.8159),
    2: (10.81, 23.28702),
    3: (4.275, 66.219487),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13
    1: (0.0, 0.0, -0.00016966, 0.0, -7.9936e-07, 0.0, 2.9138e-09, 0.0, 7.7e-11, 0.0, -1.4876e-12, 0.0),
    2: (0.0, 0.0, -0.00013003, 0.0, -8.5242e-07, 0.0, 2.7253e-08, 0.0, -2.1163e-10, 0.0, -1.3969e-12, 0.0),
    5: (0.0, -0.00037891, 0.00024109, -4.1114e-05, 4.5938e-06, 8.7306e-08, -4.4434e-08, -4.2186e-10, 3.4225e-10, 8.2545e-12, -1.8935e-12, 7.4972e-16),
    6: (0.0, -0.00036195, 0.00013866, -1.2138e-05, -2.9489e-07, 3.9458e-08, 4.4473e-08, -6.4254e-09, 1.0949e-10, 2.5726e-11, -1.7438e-12, 6.8692e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (34.261, 2.5, 1.84506),  # 1
        (21.818, 4.4, None),
        (128.904, 4.9, 1.58913),
        (-14.59, d4, None),
        (-67.105, 3.3, 1.5834),  # 5
        (-34.388, 4.88, None),
        (-11.956, 1.0, 1.781),
        (-44.532, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5659428A/embodiment-1")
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
