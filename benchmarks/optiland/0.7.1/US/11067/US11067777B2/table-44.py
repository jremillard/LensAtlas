"""Miniature camera lens, 7 elements, 0.94 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.465807

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (9.0231, -0.0065692, 6.2664e-05, 1.3477e-05, -4.5606e-07, -3.565e-08, 0.0),
    2: (-0.6116, 0.0050796, -0.015078, 0.011813, -0.0040884, 2.1724e-05, 0.0),
    3: (-28.7931, -0.027414, -0.035146, -0.022329, 0.010617, 4.4228e-24, 0.0),
    4: (77.4302, -0.0043537, -0.04332, -0.048095, 0.43622, 0.0, 0.0),
    5: (-40.2447, -0.018064, 0.0075565, 0.078484, 0.29868, 0.0, 0.0),
    6: (-56.2951, 0.012704, -0.005571, 0.18612, 0.075489, 0.0, 0.0),
    8: (-1.0946, -0.026471, -0.053383, 0.031618, 0.028483, 0.0, 0.0),
    9: (1.9271, -0.01024, -0.035852, 0.0031558, 0.070322, 0.0, 0.0),
    10: (2.6332, -0.0023697, 0.10531, 0.11544, 0.31586, 0.0, 0.0),
    11: (60.7697, 0.033597, 0.022291, 0.0066648, -0.014269, 0.0, 0.0),
    12: (3.9455, -0.030742, -0.018466, -0.016402, -0.020673, 0.0, 0.0),
    13: (3.3999, -0.081153, 0.041905, 0.025951, 0.013855, 0.0, 0.0),
    14: (0.445, -0.20225, -0.67602, 0.52265, -0.94443, 1.8758, -0.98445),
    15: (74.9201, 0.13407, -0.8273, 0.81065, -0.35203, 0.072084, -0.0056781),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.7471, 0.3729, 1.54),  # 1
    (0.9337, 2.7013, None),
    (5.2783, 0.7144, 1.55),
    (-7.6363, 0.0629, None),
    (-3.6283, 0.2567, 1.67),  # 5
    (-5.1152, 0.036, None),
    (INF, 0.0775, None),
    (1.7079, 0.619, 1.55),
    (-1.9637, 0.4838, None),
    (-1.6379, 0.23, 1.67),  # 10
    (6.7637, 0.03, None),
    (2.2315, 0.5534, 1.54),
    (-2.5082, 0.5047, None),
    (139.1335, 0.23, 1.67),
    (9.6216, 0.3273, None),  # 15
    (INF, 0.0, None),
    (INF, 0.3, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11067777B2/table-44")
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
lens = build(ROWS, angle=66.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
