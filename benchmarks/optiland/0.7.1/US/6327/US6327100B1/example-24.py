"""Zoom lens, 8 elements, 38.002 to 115 mm, f/4.28 to 10.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d7, d10, d16
    1: (0.35, 2.0, 2.26766, 8.91049, 7.088),
    2: (1.78561, 8.98372, 1.50702, 3.22697, 28.774),
    3: (2.11023, 13.09008, 1.1426, 0.95, 54.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.2252e-06, 5.9088e-08, 2.7236e-10, 4.5907e-13),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 9.2344e-05, 1.8561e-07, -6.8685e-09, 9.0798e-11),
    11: (0.0, 9.3383e-05, 5.0709e-07, -8.0068e-09, 9.0706e-12),
    15: (0.0, 1.4397e-05, -9.9242e-08, 1.2126e-09, 2.3789e-11),
}  # fmt: skip


def rows(d2, d4, d7, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (14.4546, 3.05, 1.51633),  # 1
        (-671.8706, d2, None),
        (-62.6335, 1.0, 1.79952),
        (32.4674, d4, None),
        (-26.3881, 1.1382, 1.497),  # 5
        (-35.746, 0.7146, None),
        (INF, d7, None),
        (16.9552, 5.673, 1.84666),
        (10.6607, 5.2733, 1.53996),
        (-17.7599, d10, None),  # 10
        (-14.1323, 0.5, 1.7725),
        (-44.7798, 0.1054, None),
        (-40.8798, 3.95, 1.80518),
        (-16.4958, 1.3147, None),
        (-12.8273, 1.5, 1.6968),  # 15
        (-248.8666, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-24")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
