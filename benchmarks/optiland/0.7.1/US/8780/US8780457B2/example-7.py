"""Miniature camera lens, 6 elements, 3.74 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.071823, 0.011397, 0.04175, 0.065444, -0.48179, 0.93693, -0.64782, 0.0),
    3: (37.073, 0.013738, 0.031004, -0.27508, 0.64252, -0.88682, 0.26438, 0.0),
    4: (-6.5921, 0.027355, 0.20302, -1.0189, 2.1313, -2.6896, 1.2853, 0.0),
    5: (-1.0, -0.072897, 0.43274, -1.1179, 1.8104, -1.7295, 0.73644, 0.0),
    6: (-5.3867, -0.25957, 0.26036, -0.51863, 0.6371, -0.47898, 0.15877, 0.0),
    7: (0.21461, -0.12894, -0.020494, 0.0076829, -0.0075043, 0.0033789, 0.0, 0.0),
    8: (0.2313, -0.024392, 0.011377, -0.030817, 0.0, 0.0, 0.0, 0.0),
    9: (0.99981, -0.010207, -0.019047, 0.0053343, 0.0041228, -0.0010054, 0.0, 0.0),
    10: (-0.019585, -0.027991, -0.14014, -0.010299, 0.26286, -0.17728, 0.03469, 0.0),
    11: (-1.0165, 0.12262, -0.20621, 0.10817, 0.018965, -0.019239, 0.0027011, 0.0),
    12: (-1.1536, -0.12807, -0.10145, 0.20719, -0.1416, 0.047817, -0.0079005, 0.00050955),
    13: (-4.3306, -0.1369, 0.066894, -0.021552, 0.0040844, -0.00045972, 2.9078e-05, -7.522e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.243, None),  # 1
    (1.529, 0.448, 1.544),
    (9.05, 0.262, None),
    (-3.292, 0.224, 1.64),
    (691.706, 0.157, None),  # 5
    (4.184, 0.493, 1.544),
    (-5.358, 0.163, None),
    (-2.125, 0.25, 1.608),
    (-3.529, 0.23, None),
    (-2.078, 0.625, 1.53),  # 10
    (-0.939, 0.253, None),
    (13.223, 0.533, 1.535),
    (1.095, 0.45, None),
    (INF, 0.21, 1.517),
    (INF, 0.494, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8780457B2/example-7")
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
