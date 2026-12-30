"""Projection lens with an image inside, 16 elements, 1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (0.0, 0.0, 0.002424459036134, 0.0, -4.454830046423e-05, 0.0, 1.425265262233e-07, 0.0, 1.371306437308e-08, 0.0, -2.170490577948e-11, 0.0, -4.795525981496e-12, 0.0, 4.658085814078e-14, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.0, 0.00113459930796, 0.0, -9.679801376807e-05, 0.0, 3.845783937354e-05, 0.0, -3.678418966588e-07, 0.0, -1.781596708245e-07, 0.0, 1.16164769413e-09, 0.0, 6.166093801526e-10, 0.0, 0.0, 0.0, 0.0),
    13: (-4.376988072, 0.009528860888492, 0.002797932703491, -0.00201614211518, 0.002239707630531, -0.001311358564912, -0.0008720628528504, 0.0007803777461083, 6.867947203287e-05, -0.0001711854300705, 1.18295387087e-05, 1.951027934444e-05, -2.792159927043e-06, -1.236607438586e-06, 2.291955706456e-07, 4.160575678808e-08, -8.782826005318e-09, -5.827438388101e-10, 1.322139599254e-10),
    14: (-0.212798186, 0.007853911493286, 0.007146295826835, 0.004953269825209, -0.003088265527167, -0.001625954082732, 0.001236946975319, 4.307731336383e-05, -0.0001992042415635, 2.979714383583e-05, 1.445968143059e-05, -4.212098700827e-06, -3.814468597209e-07, 2.435552712624e-07, -7.783273056747e-09, -6.544276028068e-09, 6.19881126621e-10, 6.625275081798e-11, -9.054427704936e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (86.7234, 0.5352, 1.6779),  # 1
    (4.056, 1.935, None),
    (15.2922, 0.4699, 1.89286),
    (3.6367, 1.8891, None),
    (-5.0367, 0.5081, 1.72916),  # 5
    (-41.3377, 3.7621, 1.85025),
    (-8.0887, 0.0943, None),
    (9.3356, 1.0194, 1.804),
    (-36.3306, 6.1132, None),
    (49.5556, 0.3767, 1.84666),  # 10
    (4.4103, 2.4449, 1.59282),
    (-5.5234, 4.2394, None),
    (-43.7894, 1.4113, 1.58313),
    (-5.9331, 0.0936, None),
    (11.9994, 1.9916, 1.59282),  # 15
    (-19.3937, 9.0077, None),
    (-5.639, 0.9409, 1.80518),
    (18.25, 3.4954, 1.64769),
    (-6.4845, 0.1632, None),
    (25.5301, 1.9036, 1.80518),  # 20
    (-17.2972, 8.4891, None),
    (INF, 0.9409, None),
    (-4.9351, 0.3758, 1.84666),
    (8.1269, 0.2497, None),
    (-33.1578, 1.4187, 1.59282),  # 25
    (-5.8473, 0.1482, None),
    (27.003, 4.7032, 1.59282),
    (-5.8025, 0.0466, None),
    (8.9142, 1.4387, 1.62041),
    (38.8188, 1.7871, None),  # 30
    (INF, 8.7002, 1.63854),
    (INF, 2.6363, None),
    (INF, 0.5173, 1.51633),
    (INF, 0.0, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10890691B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


out = {}
lens = build(ROWS)
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
