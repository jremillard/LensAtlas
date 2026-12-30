"""Telephoto lens, 6 elements, 15.34 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 3.87263

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0849, -0.0004684, -0.000251, 0.0002371, -0.000143, 5.494e-05, -1.4e-05, 2.21e-06, -2.1e-07, 8.295e-09),
    3: (58.1696, 0.0029603, -0.013097, 0.016894, -0.009082, 0.0008039, 0.001337, -0.00063, 0.000114, -7.6346e-06),
    4: (-57.7358, 0.01122, -0.028724, 0.018359, 0.022519, -0.042806, 0.028327, -0.00946, 0.001598, -0.00010877),
    5: (-27.1846, -0.0076488, 0.041548, -0.11724, 0.19867, -0.19406, 0.11088, -0.03661, 0.00647, -0.00047368),
    6: (-99.0, -0.00699, 0.12409, -0.25086, 0.2963, -0.22669, 0.11269, -0.03485, 0.006049, -0.00044802),
    7: (-0.7454, -0.0033779, 0.12896, -0.2493, 0.29097, -0.23173, 0.12636, -0.04438, 0.00889, -0.00076327),
    8: (0.1007, -0.024786, 0.059767, -0.11289, 0.16238, -0.16145, 0.10269, -0.0391, 0.008064, -0.00069023),
    9: (-0.093, -0.015576, 0.0081921, -0.024575, 0.050694, -0.060244, 0.041792, -0.01666, 0.003528, -0.00030674),
    10: (3.984, 0.0058384, -0.021169, 0.021142, -0.023178, 0.016159, -0.0069, 0.001761, -0.00026, 1.8251e-05),
    11: (0.8994, -0.0034241, -0.010103, 0.019157, -0.031877, 0.027143, -0.01314, 0.003683, -0.00056, 3.6574e-05),
    12: (-5.8204, -0.1484, 0.077137, -0.011816, -0.037349, 0.044786, -0.02516, 0.007857, -0.00131, 9.0206e-05),
    13: (-0.2432, -0.15274, 0.093084, -0.048491, 0.013908, 0.0023024, -0.00398, 0.001605, -0.0003, 2.2487e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.0377, 0.6216, 1.55),  # 1
    (INF, 1.6784, 1.55),  # 2: stop
    (39.5677, 0.2079, None),
    (14.3011, 0.35, 1.55),
    (33.9202, 0.08, None),  # 5
    (1000.0, 0.2, 1.65),
    (4.7298, 0.1263, None),
    (3.6339, 0.4633, 1.55),
    (4.7054, 2.7926, None),
    (-11.7699, 0.4088, 1.67),  # 10
    (-5.3722, 0.177, None),
    (6.3687, 0.28, 1.55),
    (2.8383, 2.7877, None),
    (INF, 0.2, 1.52),
    (INF, 3.1764, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11656436B2/table-7")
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
lens = build(ROWS, angle=9.85)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
