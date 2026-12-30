"""Miniature camera lens, 6 elements, 4.055 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 2.0275

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.45963, -0.016074927, 0.004945549, -0.010875544, 0.013310939, -0.010466726, 0.002451649, -0.000662),
    3: (-0.37983, -0.049577103, 0.005774298, 0.007486289, -0.006305638, -0.016972257, 0.006959908, -0.001460599),
    4: (-4.9505, 0.002323515, -0.035958521, 0.007855192, 0.03518964, -0.075518138, 0.030605888, -0.004623072),
    5: (11.065, -0.038526542, -0.037970721, -0.0438481, 0.055787071, -0.069231215, 0.027972544, -0.000563),
    6: (-14189000.0, -0.072109362, -0.025750928, -0.064257784, -0.009609297, 0.02779729, 0.004079943, -0.001739984),
    7: (-4551400.0, -0.048533915, 0.027809225, -0.13968715, 0.15418043, -0.086534123, 0.020893147, -0.000110826),
    8: (2.867, -0.040961239, 0.060917299, 0.079219557, -0.055872389, -0.012165396, 0.020295695, -0.00483),
    9: (-0.34626, -0.001293472, -0.027208798, 0.065295076, -0.035991333, 0.018417469, -0.002844988, -4.93e-05),
    10: (-15.999, 0.061287263, -0.21066279, 0.35941664, -0.43115533, 0.30182784, -0.112, 0.016729399),
    11: (-14.528, -0.14708138, 0.23147969, -0.25824423, 0.17146599, -0.063671071, 0.012373569, -0.00099),
    12: (-16.988, -0.14708138, 0.031587749, -0.002289016, -0.000271302, 1.49381e-05, 7.71611e-06, -7.4e-07),
    13: (-10.643, -0.11166705, 0.016101909, -0.002977514, 0.000324, -1.77e-05, 3.63e-07, -3.14e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.848, 0.269, 1.535),  # 1
    (INF, 0.12, 1.535),  # 2: stop
    (2.329, 0.086, None),
    (2.252, 0.449, 1.514),
    (4.94, 0.278, None),  # 5
    (-113.728, 0.187, 2.085837),
    (-90.25, 0.34, None),
    (-2.764, 0.522, 1.53),
    (-1.463, 0.05, None),
    (-2.465, 0.249, 1.614),  # 10
    (-8.986, 0.268, None),
    (2.408, 0.956, 2.080749),
    (1.962374, 0.699, None),
    (INF, 0.21, 1.5168),
    (INF, 0.675, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10209492B1/embodiment-2")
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
lens = build(ROWS, angle=40.895)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
