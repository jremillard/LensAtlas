"""Zoom lens, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d20, d24
    1: (0.19, 3.61, 1.13, 0.21, 0.9989231),
    2: (2.92, 0.89, 0.63, 0.71, 0.9924221),
    3: (3.69, 0.12, 1.13, 0.21, 0.9855693),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-4.74807, 0.0277708, -0.0114986, 0.00339503, -0.000184323),
    20: (-440.703, -0.0304198, 0.0708406, -0.0614165, 0.0),
    21: (-121.682, 0.278408, -0.144633, 0.0, 0.0),
    22: (108.476, 0.449553, -0.25051, 0.0658503, 0.0),
}  # fmt: skip


def rows(d5, d10, d17, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (19.036, 0.18, 1.84666),  # 1
        (4.937, 1.07, 1.696797),
        (-19.999, 0.04, None),
        (4.32, 0.64, 1.834807),
        (11.146, d5, None),  # 5
        (11.105, 0.12, 1.882997),
        (1.228, 0.52, None),
        (-1.547, 0.12, 1.658441),
        (1.804, 0.45, 1.846659),
        (-10.12, d10, None),  # 10
        (2.412, 0.49, 1.48749),
        (-11.439, 0.17, None),
        (INF, 0.38, None),
        (INF, 0.19, 1.523),
        (INF, 0.67, 1.4165),  # 15
        (INF, 0.19, 1.523),
        (INF, d17, None),
        (1.575, 0.12, 1.84666),
        (0.936, 0.79, 1.6691),
        (-8.267, d20, None),  # 20
        (-4.13, 0.14, 1.6691),
        (9.475, 0.18, None),
        (INF, 0.83, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5771123A/embodiment-2")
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
