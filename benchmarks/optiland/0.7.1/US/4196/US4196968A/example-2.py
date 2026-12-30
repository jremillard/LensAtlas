"""Zoom lens, 9 elements, 1 to 1.46 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d18
    1: (0.6412, 1.496737),
    2: (0.3652, 1.671892),
    3: (0.1209, 1.898007),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.0252119, 0.104986, 0.20058, -0.338823),
}  # fmt: skip


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (2.9614, 0.1422, 1.58913),  # 1
        (9.1414, 0.0041, None),
        (1.8778, 0.0488, 1.8061),
        (0.6423, 0.3088, None),
        (7.179, 0.0528, 1.6779),  # 5
        (1.2023, 0.1881, None),
        (1.1365, 0.1219, 1.80518),
        (2.2346, d8, None),
        (1.7117, 0.2832, 1.8061),
        (-5.6534, 0.0926, None),  # 10
        (0.8377, 0.1016, 1.8061),
        (2.6212, 0.0913, None),
        (-2.1878, 0.1593, 1.84666),
        (0.8525, 0.0731, None),
        (-8.3985, 0.0914, 1.51633),  # 15
        (-0.9428, 0.0041, None),
        (-34.2275, 0.0943, 1.51633),
        (-1.1567, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4196968A/example-2")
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
