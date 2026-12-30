"""Zoom lens, 10 elements, 39.3 to 130.01 mm, f/3.8 to 9.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d18
    1: (2.79, 14.31, 9.781554),
    2: (10.96, 7.17, 30.309534),
    3: (16.56, 2.11, 69.394766),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 5.8708e-05, 1.11792e-07, -1.5982e-09, 0.0),
    14: (0.0, 5.4323e-05, 3.0075e-08, 1.2396e-09, 3.8473e-12),
}  # fmt: skip


def rows(d4, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-34.092, 1.4, 1.84666),  # 1
        (-48.183, 0.1, None),
        (39.535, 3.36, 1.48749),
        (-54.3, d4, None),
        (-16.595, 1.4, 1.734),  # 5
        (17.771, 3.32, 1.80518),
        (38.661, 0.2, None),
        (20.673, 1.4, 1.69895),
        (11.18, 3.54, 1.62041),
        (-96.648, 0.2, None),  # 10
        (46.11, 2.93, 1.58913),
        (-18.501, 0.92, None),
        (INF, d13, None),
        (-86.818, 2.82, 1.58547),
        (-27.35, 3.44, None),  # 15
        (-12.308, 1.5, 1.7725),
        (150.518, 2.0, 1.80518),
        (-1129.128, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5838500A/embodiment-3")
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
