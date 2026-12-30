"""Projection zoom lens, 12 elements, 5.75 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 0.28  # no value depends on it

POSITIONS = {  # d2, d10, d17, d27
    1: (19.09, 13.36, 4.33, 0.0229964),
    2: (19.14, 14.1, 3.54, 0.04327935),
    3: (18.83, 12.95, 5.01, -0.007535135),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 1.2958e-05, -5.2126e-09, 5.8389e-14, 1.2167e-15, -4.8653e-19, 6.1557e-23, 2.6708e-28, 0.0, 0.0),
    2: (-3.69518, -3.8295e-06, 3.6772e-08, -3.566e-11, 3.1445e-14, -6.0168e-17, 6.8482e-20, -1.5695e-23, 0.0, 0.0),
    5: (0.0, 6.5689e-06, -1.0371e-09, -1.1112e-11, -3.8339e-15, 2.1275e-18, 3.9928e-20, -5.7601e-24, 1.7235e-26, 5.7579e-29),
    6: (0.01229, 2.1644e-05, -6.5179e-08, -5.6256e-11, -1.1387e-13, -8.4791e-18, 8.874e-19, -8.9537e-22, 4.7937e-24, -1.9438e-26),
    24: (-0.68717, -1.8729e-05, 8.5057e-08, 4.7705e-10, -4.6594e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    25: (-1.53165, 3.0179e-05, 3.4374e-07, -1.6739e-09, 2.0084e-11, -8.4331e-16, -2.5548e-22, -1.1704e-25, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d10, d17, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-60.27, 6.4, 1.5247),  # 1
        (58.787, d2, None),
        (47.489, 1.7, 2.0027),
        (31.173, 2.7, None),
        (39.447, 1.5, 1.5247),  # 5
        (19.243, 17.7, None),
        (-59.857, 10.3, 1.7725),
        (46.585, 2.9, None),
        (41.187, 9.7, 1.7174),
        (-96.095, d10, None),  # 10
        (23.605, 1.5, 1.7725),
        (15.609, 2.4, None),
        (27.326, 8.6, 1.7847),
        (476.034, 1.7, None),
        (-32.608, 9.3, 1.497),  # 15
        (-22.997, 2.1, None),
        (INF, d17, None),
        (-22.554, 1.5, 1.834),
        (663.506, 0.3, None),
        (19.531, 4.8, 1.497),  # 20
        (-34.402, 0.3, None),
        (37.77, 1.5, 1.9229),
        (19.242, 0.3, None),
        (17.701, 6.4, 1.4875),
        (-22.199, 24.0, None),  # 25
        (INF, 1.1, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864175B2/example-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
