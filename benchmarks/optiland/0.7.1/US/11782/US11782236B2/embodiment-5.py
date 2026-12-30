"""Wide-angle lens, 6 elements, 3.51 mm, f/1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 2.01724

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (93.128, 0.10005, -0.047676, 0.056032, -0.053284, 0.034497, -0.014233, 0.003591, -0.00051146, 3.1023e-05),
    3: (-34.281, 0.10667, 0.056082, -0.2447, 0.51399, -0.64813, 0.51384, -0.24852, 0.067167, -0.0078121),
    5: (-1.512, 0.065424, -0.2455, 1.0575, -2.7183, 4.4251, -4.5703, 2.8925, -1.0183, 0.15119),
    6: (-98.951, 0.0034465, -0.18553, 1.0296, -3.2507, 6.2038, -7.305, 5.1807, -2.0266, 0.33454),
    7: (49.915, -0.021281, 0.15651, -0.93109, 2.3396, -3.1738, 2.0883, -0.20881, -0.4969, 0.19584),
    8: (3.693, 0.068675, -0.4931, 0.39661, 0.068028, 0.22629, -1.2085, 1.3908, -0.6785, 0.12535),
    9: (28.985, -0.12781, 0.33895, -2.6593, 6.6779, -8.6949, 6.4781, -2.7504, 0.61488, -0.055994),
    10: (-93.959, -0.10109, 0.27689, -0.90668, 1.4258, -1.3174, 0.76081, -0.26796, 0.052361, -0.0043344),
    11: (39.636, -0.094292, 0.26146, -0.52962, 0.46998, -0.18904, 0.024449, 0.0059724, -0.002266, 0.00020604),
    12: (-3.4433, -0.066012, -0.027055, 0.087652, -0.097677, 0.059827, -0.020324, 0.0038442, -0.00038108, 1.5476e-05),
    13: (-40.61, -0.027624, -0.045355, 0.041646, -0.017726, 0.0044041, -0.00066158, 5.899e-05, -2.8708e-06, 5.8632e-08),
    14: (-4.9299, -0.047451, 0.013148, -0.0021748, 0.00011847, 2.1551e-05, -4.9383e-06, 4.3336e-07, -1.8395e-08, 3.0611e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -1.103, None),  # 1
    (-19.685, 0.247, 1.5444),
    (733.848, 0.856, None),
    (INF, -0.182, None),  # 4: stop
    (2.531, 0.543, 1.5444),  # 5
    (3406.508, 0.487, None),
    (-8.578, 0.507, 1.5444),
    (-3.423, 0.034, None),
    (-8.66, 0.406, 1.661),
    (6.561, 0.132, None),  # 10
    (-13.458, 1.351, 1.5444),
    (-0.814, 0.098, None),
    (23.766, 0.554, 1.5385),
    (0.816, 0.76, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.536, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11782236B2/embodiment-5")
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
lens = build(ROWS, angle=48.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
