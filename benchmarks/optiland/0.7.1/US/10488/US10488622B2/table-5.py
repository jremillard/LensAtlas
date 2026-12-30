"""Miniature camera lens, 7 elements, 4.096 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.78578

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.179, -0.039291, -0.015291, 0.016017, 0.011327, -0.021395, 0.0083173, 0.0),
    3: (-3.212, 0.042034, -0.031983, -0.055924, 0.074097, 0.13913, -0.15497, 0.0),
    4: (-12.789, -0.049781, -0.040018, 0.012008, 0.023665, -0.052887, 0.0086536, 0.0),
    5: (258.14, -0.1316, 0.014041, -0.0084923, 0.00093338, -0.017727, -0.02273, 0.020901),
    6: (0.0, 0.045881, 0.0011826, -0.0073854, -0.012794, 0.0015931, 0.0035574, -0.0018789),
    7: (0.0, -0.032145, 0.011807, -0.0014565, 0.00060512, -0.0021804, 0.00056264, -0.00046708),
    8: (-18.601, -0.1063, -0.015389, -0.0050313, 0.01215, 0.0058732, -8.9923e-06, -0.0015444),
    9: (4.2539, -0.028803, -0.015134, 0.00026737, -0.00082624, 0.0002463, 0.0, 0.0),
    10: (-143.95, 0.019618, 0.019952, -0.010254, -0.00062854, 0.00065859, 0.0, 0.0),
    11: (-3.9029, -0.069329, 0.02423, -0.0017266, 0.00059108, 0.0, 0.0, 0.0),
    12: (4.4732, -0.018923, 0.0019067, 0.00059917, -0.00020044, 0.0, 0.0, 0.0),
    13: (-0.23882, -0.00057732, -0.00032913, -0.00046661, 2.8712e-05, 0.0, 0.0, 0.0),
    14: (-1.5258, -0.0042037, -0.0015244, 4.3988e-05, -0.00011532, 0.0, 0.0, 0.0),
    15: (-5.2253, -0.0080015, 0.0020157, -0.00036193, 4.8378e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.1011, 0.076, 1.6713),  # 1
    (INF, 0.104, 1.6713),  # 2: stop
    (0.7992, 0.35, None),
    (2.58, 0.65, 1.5445),
    (-17.2604, 0.03, None),  # 5
    (-2710.177, 0.304, 1.6713),
    (3673.1129, 0.219, None),
    (3.6706, 0.687, 1.6713),
    (3.5602, 0.351, None),
    (-13.6172, 1.049, 1.5352),  # 10
    (-0.9197, 0.02, None),
    (5.5486, 0.216, 1.729),
    (3.9826, 0.1, None),
    (3.8998, 0.304, 1.5352),
    (0.8883, 1.154, None),  # 15
    (INF, 0.21, 1.5168),
    (INF, 0.904, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10488622B2/table-5")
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
lens = build(ROWS, angle=37.55)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
