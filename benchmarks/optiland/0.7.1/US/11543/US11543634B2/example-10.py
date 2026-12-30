"""Miniature camera lens, 7 elements, 6.24 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0035, -0.0023677, -0.0017845, 0.0029817, -0.0053096, 0.0052651, -0.0032698, 0.0012138, -0.00025023, 2.1653e-05),
    3: (-1.9887, -0.024661, 0.049004, -0.046254, 0.029486, -0.011066, 0.0011767, 0.00077776, -0.00031811, 3.7187e-05),
    4: (98.9167, -0.043431, 0.059041, -0.055971, 0.033268, -0.0018274, -0.012162, 0.0083525, -0.0023718, 0.00025616),
    5: (0.0475, -0.16523, 0.17192, -0.30894, 0.39086, -0.24078, 0.022683, 0.053471, -0.027593, 0.0042772),
    6: (-0.0506, -0.1732, 0.1422, -0.24309, 0.24655, 0.064523, -0.36396, 0.31879, -0.12002, 0.01714),
    7: (-1.2192, -0.005572, 0.02721, -0.071613, 0.32406, -0.63116, 0.84549, -0.75801, 0.38738, -0.082189),
    8: (-35.9549, -0.020489, 0.061443, 0.016632, -0.070741, 0.16168, -0.19045, 0.10567, -0.019547, -0.0013092),
    9: (-1.2942, -0.044928, 0.085623, -0.089719, 0.22625, -0.44363, 0.57994, -0.47293, 0.21186, -0.03833),
    10: (99.0, -0.10628, -0.063736, 0.4058, -1.5333, 3.3751, -4.6021, 3.798, -1.7453, 0.34208),
    11: (23.2098, -0.098761, 0.0074559, 0.06676, -0.28147, 0.5459, -0.62045, 0.41798, -0.15577, 0.024902),
    12: (-59.5272, -0.10435, -0.030981, 0.012684, 0.023889, -0.052632, 0.04803, -0.022124, 0.0050721, -0.00046005),
    13: (-54.5328, -0.091477, 0.042584, -0.055983, 0.044019, -0.021517, 0.0044648, -0.0001462, 0.00018507, -1.905e-05),
    14: (2.4163, -0.20548, 0.19648, -0.15787, 0.10588, -0.050183, 0.015648, -0.0030331, 0.00033065, -1.5485e-05),
    15: (-99.0, -0.20715, 0.1776, -0.13595, 0.085427, -0.038632, 0.011518, -0.0021351, 0.00022307, -1.001e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.7934, None),  # 1
    (1.9044, 1.2435, 1.55),
    (-11.9401, 0.03, None),
    (48.9039, 0.24, 1.67),
    (2.4581, 0.0403, None),  # 5
    (2.0195, 0.2668, 1.65),
    (2.4758, 0.3956, None),
    (12.0682, 0.24, 1.55),
    (4.1631, 0.4664, None),
    (4211.8285, 0.3662, 1.67),  # 10
    (-10.8628, 0.7385, None),
    (4.2561, 0.2863, 1.55),
    (3.716, 0.5237, None),
    (-4.8102, 0.4128, 1.54),
    (-308.2778, 0.392, None),  # 15
    (INF, 0.11, 1.52),
    (INF, 0.298, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11543634B2/example-10")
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
