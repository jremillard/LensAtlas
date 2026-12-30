"""Miniature camera lens, 5 elements, 4.22 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-17.61968, -0.01001091, 0.6414825, -0.4834842, 0.9451157, -9.295454, 28.71818, -43.57278, 36.20708, -15.77544, 2.785068),
    2: (-99.0, -0.007057023, -0.2344211, 1.296151, -7.420864, 24.06558, -48.71171, 63.55979, -51.57143, 23.44193, -4.535298),
    3: (19.30001, -0.01656705, -0.2472372, 1.12419, -6.124648, 20.88744, -45.84212, 66.28776, -59.70829, 29.87684, -6.280523),
    4: (-1.09804464, 0.06965972, -0.5137852, 2.081585, -6.557301, 17.06139, -34.61227, 50.74081, -47.77118, 25.10409, -5.501663),
    5: (9e-06, 0.1833697, -0.4485171, -1.851231, 9.637982, -13.53605, -12.52227, 64.39297, -85.49396, 51.77907, -12.26156),
    6: (-0.9998739175, 0.1072057, 1.090396, -12.3807, 53.08647, -128.6913, 192.3636, -181.44, 105.4949, -34.60109, 4.913246),
    7: (-89.30001, -0.02724368, 0.8478033, -3.575196, 11.36761, -24.19028, 33.48459, -30.58899, 17.92322, -6.108252, 0.9177311),
    8: (-13.32932, 0.1013356, -0.3698592, 1.889138, -4.740764, 8.562247, -11.2581, 9.672872, -5.036014, 1.438046, -0.1725862),
    9: (-51.04966, 0.472068, -0.7850973, 0.5602258, -1.546355, 3.449, -3.952901, 2.545047, -0.933359, 0.1815323, -0.01448102),
    10: (-4.000009, 0.1141694, -1.041113, 2.728863, -4.805668, 5.594656, -4.278359, 2.124665, -0.6580447, 0.1150239, -0.008628135),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5517, 0.748, 1.544884),  # 1
    (12.1695, 0.0747, None),
    (67.835, 0.3603, 1.613986),
    (5.391, 0.4778, None),
    (-10.0271, 0.4788, 1.544884),  # 5
    (-6.6952, 0.4419, None),
    (-3.5241, 0.4114, 1.633506),
    (-4.3631, 0.0816, None),
    (1.5001, 0.5413, 1.544884),
    (1.072, 0.5665, None),  # 10
    (INF, 0.145, 1.51633),
    (INF, 0.4258, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9335512B2/example-15")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
