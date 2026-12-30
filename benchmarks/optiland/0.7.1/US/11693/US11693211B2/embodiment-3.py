"""Miniature camera lens, 5 elements, 3.792 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.72364

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.38517, -0.016972, 0.1265, -0.40167, 0.68014, -0.97225, 0.78384, -0.35007),
    3: (90.011, -0.027127, -0.22077, 1.1309, -3.0733, 4.2097, -3.2124, 1.0923),
    4: (59.033, 0.0257, 0.11455, 0.10194, -0.25828, -0.37123, 0.9508, -0.35001),
    5: (9.2962, -0.070547, 1.1925, -6.2743, 20.963, -41.933, 45.851, -21.399),
    6: (35.655, -0.25328, 0.45497, -3.4057, 13.097, -25.856, 26.243, -10.887),
    7: (53.981, -0.20843, -0.053239, 0.40933, -0.76489, 1.0456, -0.6698, 0.14298),
    8: (25.149, -0.080853, 0.061912, -0.12982, 0.13265, -0.060942, 0.013142, -0.0010905),
    9: (-0.98815, 0.23952, -0.22685, 0.18183, -0.09205, 0.027484, -0.0044513, 0.00029987),
    10: (-10.902, -0.063171, 0.030124, -0.0056924, 0.00078081, -0.00013853, 1.954e-05, -1.1346e-06),
    11: (-15.143, -0.076926, 0.035536, -0.014818, 0.0037999, -0.00059588, 5.4444e-05, -2.1826e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.261, None),  # 1
    (1.293, 0.541, 1.5446),
    (22.753, 0.051, None),
    (12.548, 0.215, 1.6614),
    (2.627, 0.444, None),  # 5
    (-8.108, 0.244, 1.6614),
    (-8.927, 0.478, None),
    (-12.468, 0.596, 1.5446),
    (-1.257, 0.361, None),
    (-1.518, 0.279, 1.5444),  # 10
    (3.053, 0.4, None),
    (INF, 0.21, 1.5168),
    (INF, 0.382, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11693211B2/embodiment-3")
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
lens = build(ROWS, angle=39.56)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
