"""Miniature camera lens, 6 elements, 4.122 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.87344

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.44744, 0.0030863, -0.013888, -0.019237, 0.0093463, 0.0023034, 0.010576, -0.022049),
    3: (-2.3147, -0.14443, 0.093713, -0.021871, -0.019982, 0.012521, -0.0018606, -0.016208),
    4: (12.302, -0.16915, 0.1771, -0.056734, -0.01811, 0.014167, 0.010395, -0.017432),
    5: (4.6534, -0.05411, 0.074981, -0.027772, 0.017784, -0.030352, 0.043617, -0.027198),
    6: (0.0, -0.057951, 0.0024435, -0.015846, -0.019345, 0.028662, -0.022936, 0.011983),
    7: (-0.34478, -0.06775, -0.026242, 0.0018552, 0.003242, -0.013559, 0.0087974, -0.0018882),
    8: (-44.727, -0.12234, 0.071539, -0.013878, -0.00013572, 0.0024919, -0.0012829, 0.00015615),
    9: (16.269, -0.12366, 0.060219, -0.00097713, -0.0021187, -0.00032703, 0.0001118, -8.9313e-08),
    10: (-2.8858, -0.059055, 0.002369, -0.00067706, -0.0011081, 0.00058046, -0.00018464, 2.4932e-05),
    11: (0.0, 0.039518, -0.032236, 0.0089722, -0.0015516, 0.00017853, -1.5658e-05, 9.1118e-07),
    12: (-1.6372, 0.022764, -0.015538, 0.0058393, -0.0009872, 8.9929e-05, -4.2344e-06, 6.9361e-08),
    13: (-165.92, 0.0064718, -0.0082377, 0.0026601, -0.00051104, 5.2722e-05, -2.6676e-06, 5.727e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.838, 0.2, 1.5439),  # 1
    (INF, 0.23, 1.5439),  # 2: stop
    (5.609, 0.088, None),
    (5.733, 0.404, 1.6448),
    (3.051, 0.307, None),  # 5
    (8.773, 0.604, 1.5439),
    (-5.345, 0.267, None),
    (-4.301, 0.362, 1.7174),
    (-15.103, 0.257, None),
    (3.061, 0.56, 1.713),  # 10
    (-46.883, 0.853, None),
    (-1.337, 0.231, 1.5352),
    (-15.741, 0.35, None),
    (INF, 0.21, 1.5168),
    (INF, 0.183, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10606029B2/table-1")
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
lens = build(ROWS, angle=43.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
