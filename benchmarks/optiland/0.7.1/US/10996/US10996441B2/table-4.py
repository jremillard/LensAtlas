"""Miniature camera lens, 7 elements, 4.22 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.7692, 0.016171, -0.016516, 0.097386, -0.30951, 0.58799, -0.68597, 0.48276, -0.18714, 0.030431),
    3: (-3.5398, -0.024955, 0.00041652, 0.11503, -0.40337, 0.86546, -1.1057, 0.84493, -0.35512, 0.062481),
    4: (-13.0301, 0.014898, -0.029773, 0.083903, -0.20365, 0.43372, -0.56903, 0.44205, -0.18703, 0.032814),
    5: (-22.6897, -0.068165, -0.011503, 0.14964, -0.49827, 0.96961, -1.1665, 0.84891, -0.34076, 0.057584),
    6: (31.5984, -0.07343, 0.11073, -0.17769, 0.32652, -0.60803, 0.72248, -0.46678, 0.1492, -0.017753),
    7: (-5.3434, -0.010704, -0.069385, 0.53081, -1.4162, 2.1544, -2.0879, 1.2795, -0.44832, 0.067924),
    8: (0.0, 0.077172, -0.42102, 0.82545, -0.95853, 0.66184, -0.21908, -0.0034441, 0.02329, -0.0050018),
    9: (-8.0448, 0.15955, -0.43057, 0.35134, 0.23878, -0.88722, 0.99881, -0.57333, 0.16575, -0.019047),
    10: (18.9387, 0.085935, -0.11269, -0.18828, 0.68684, -0.99233, 0.83275, -0.4114, 0.11059, -0.012531),
    11: (50.0, -0.11726, 0.11264, -0.20484, 0.26826, -0.22917, 0.12649, -0.042417, 0.0077567, -0.00059233),
    12: (-10.9807, 0.056032, -0.11503, 0.090292, -0.058183, 0.027343, -0.0084822, 0.0016174, -0.00016978, 7.4572e-06),
    13: (0.0, 0.012185, -0.020564, -0.018626, 0.024704, -0.011741, 0.0030077, -0.00043968, 3.453e-05, -1.1311e-06),
    14: (-0.8069, 0.066277, -0.073903, 0.070801, -0.033146, 0.0091292, -0.0015567, 0.00016198, -9.4365e-06, 2.3612e-07),
    15: (0.0, 0.028567, -0.051091, 0.041135, -0.017722, 0.0045205, -0.00071307, 6.8443e-05, -3.6543e-06, 8.2911e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.3227, None),  # 1
    (1.9811, 0.4168, 1.54),
    (3.0359, 0.1673, None),
    (2.9845, 0.5498, 1.55),
    (129.5812, 0.2232, None),  # 5
    (-9.0541, 0.22, 1.67),
    (7.7032, 0.206, None),
    (18.3738, 0.2555, 1.55),
    (-8.9296, 0.2346, None),
    (-8.4648, 0.4192, 1.67),  # 10
    (-361.2916, 0.2964, None),
    (1.8352, 0.4855, 1.55),
    (9.978, 0.8266, None),
    (-1.354, 0.3, 1.54),
    (-8.7391, 0.5499, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10996441B2/table-4")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
