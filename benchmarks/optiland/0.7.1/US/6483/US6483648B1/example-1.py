"""Zoom lens, 13 elements, 14.36 to 140.5 mm, f/3.85 to 4.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d13, d16, d19, d24
    1: (1.2, 23.4, 2.969, 18.964, 34.027269),
    2: (21.358, 7.889, 11.179, 13.077, 47.773899),
    3: (34.134, 1.122, 37.599, 1.9, 48.070226),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.0531e-06, 3.6708e-09, 1.91e-10, 0.0),
    8: (0.0, -8.4129e-06, -3.0713e-08, -1.5671e-09, 1.3072e-11),
    15: (0.0, -2.609e-05, -2.5338e-08, 1.9102e-10, -1.7629e-12),
    23: (0.0, -6.2426e-06, -9.1416e-09, -1.1515e-10, -2.3728e-14),
    24: (0.0, 9.5538e-06, -6.6795e-09, -1.3701e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (91.994, 1.5, 1.84666),  # 1
        (46.027, 8.6, 1.60311),
        (-477.912, 0.1, None),
        (38.093, 5.0, 1.497),
        (147.554, d5, None),  # 5
        (90.488, 0.85, 1.7725),
        (14.432, 5.378, None),
        (-29.591, 0.85, 1.78386),
        (33.478, 0.1, None),
        (32.89, 4.7, 1.84666),  # 10
        (-22.731, 0.536, None),
        (-18.454, 0.75, 1.741),
        (164.135, d13, None),
        (INF, 0.85, None),
        (21.823, 3.75, 1.48749),  # 15
        (-25.687, d16, None),
        (-34.785, 0.8, 1.84666),
        (-39.906, 0.8, 1.6968),
        (304.185, d19, None),
        (31.932, 5.823, 1.497),  # 20
        (-34.866, 0.7, 1.80518),
        (-358.865, 0.1, None),
        (72.193, 3.533, 1.60311),
        (-45.125, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483648B1/example-1")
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
