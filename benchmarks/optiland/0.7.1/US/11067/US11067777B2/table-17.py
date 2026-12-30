"""Miniature camera lens, 7 elements, 1.77 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.05978

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-24.3272, 0.00068267, -4.4138e-05, -1.1921e-05, 1.4366e-06, -3.565e-08),
    2: (-0.8336, -0.0077091, 0.0075611, 0.0012424, -6.7543e-05, 2.1724e-05),
    3: (0.1306, -0.0046831, -0.010896, -0.00073305, -0.0093674, 0.0),
    4: (1.1466, 0.009885, -0.0060073, -0.017746, -0.0079165, 0.0),
    5: (10.5504, -0.0065796, -0.015266, -0.019806, 0.0037757, 0.0),
    6: (-87.7995, 0.012053, -0.01251, -0.00023681, -0.0042086, 0.0),
    8: (0.8547, -0.0046173, 0.0029038, 0.0, 0.0, 0.0),
    9: (1.2367, -0.021963, 0.0201, 0.012274, -0.0039201, 0.0),
    10: (-53.2697, -0.12372, 0.030546, -0.012989, -0.0091424, 0.0),
    11: (-14.9712, -0.073274, 0.058009, -0.023956, 0.0035057, 0.0),
    12: (-99.0, -0.011194, 0.0093777, -7.5203e-05, -0.0022685, 0.0),
    13: (-3.3308, -0.0080365, -0.013992, -0.00062508, 0.00052142, 0.0),
    14: (0.6322, -0.025506, -0.042679, 0.010714, 0.00017708, 0.0),
    15: (0.0, -0.081195, 0.0093658, -0.00019208, -1.7325e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.337, 0.25, 1.54),  # 1
    (1.1202, 1.9335, None),
    (1.7766, 0.3255, 1.55),
    (2.6875, 0.3721, None),
    (-6.1625, 0.239, 1.67),  # 5
    (-12.4059, 0.2456, None),
    (INF, -0.2266, None),
    (2.3197, 0.6872, 1.55),
    (-2.7036, 0.5571, None),
    (3.4791, 0.26, 1.67),  # 10
    (1.907, 0.1335, None),
    (4.697, 1.2182, 1.54),
    (-1.4966, 0.3868, None),
    (-3.2147, 0.25, 1.67),
    (4.033, 0.8681, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11067777B2/table-17")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=75.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
