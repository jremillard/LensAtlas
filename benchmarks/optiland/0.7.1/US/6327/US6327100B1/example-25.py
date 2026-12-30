"""Zoom lens, 8 elements, 38.897 to 131.1 mm, f/4.33 to 11.8. Optiland 0.7.1.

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
    1: (0.37017, 2.0, 1.33156, 9.0, 7.082689),
    2: (1.51923, 9.46621, 0.70578, 3.66752, 26.714671),
    3: (1.70067, 15.38094, 0.555, 0.95, 59.150868),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.6416e-06, 2.9459e-08, 4.7002e-10, -2.3451e-12),
    5: (0.0, -2.0608e-05, -5.3538e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 8.7152e-05, 1.2204e-08, -3.1142e-09, 4.7041e-11),
    11: (0.0, 8.4612e-05, 5.5309e-07, -7.3453e-09, -1.4465e-11),
    15: (0.0, 3.1681e-05, -9.7381e-08, 9.2552e-10, 3.5899e-11),
}  # fmt: skip


def rows(d2, d4, d7, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (14.7061, 3.05, 1.51633),  # 1
        (-158.1131, d2, None),
        (-60.6963, 1.0, 1.79952),
        (35.1034, d4, None),
        (-28.5115, 1.0933, 1.497),  # 5
        (-49.4509, 0.7993, None),
        (INF, d7, None),
        (17.3966, 5.5443, 1.84666),
        (10.4518, 5.8476, 1.53996),
        (-16.8542, d10, None),  # 10
        (-13.928, 0.5, 1.7725),
        (-159.6178, 0.2675, None),
        (-86.9727, 3.3785, 1.80518),
        (-17.086, 1.3667, None),
        (-12.5327, 1.5, 1.6968),  # 15
        (-101.4662, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-25")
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
