"""Miniature camera lens, 6 elements, 4.285 mm, f/2.2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.54739, 0.00050147, -0.0068324, -0.023497, -0.0042466, -0.008314, 0.0081663, -0.010044),
    2: (13.168, -0.12736, 0.084639, -0.038075, -0.033065, 0.0091287, 0.0037696, -0.0037679),
    3: (31.921, -0.14871, 0.19752, -0.057311, -0.027017, 0.0083355, 0.012851, -0.0081207),
    4: (5.7595, -0.029041, 0.074, -0.025261, 0.018383, -0.034788, 0.04191, -0.01829),
    5: (0.0, -0.063622, -0.014976, -0.015067, -0.011804, 0.035787, -0.017509, 0.018875),
    6: (-28.969, -0.078071, -0.017736, 0.011707, 0.006539, -0.013478, 0.0091582, -0.0010926),
    7: (-31.845, -0.12452, 0.071637, -0.013787, -0.00026973, 0.002516, -0.0012755, 0.00010993),
    8: (-35.975, -0.12014, 0.059895, -0.0012821, -0.0021414, -0.00032226, 0.00011404, -1.653e-06),
    9: (-2.2251, -0.061851, 0.00099233, 0.0005069, -0.00093694, 0.00059735, -0.0001913, 1.87e-05),
    10: (0.0, 0.020557, -0.027882, 0.0089566, -0.0015926, 0.0001679, -1.6536e-05, 1.1553e-06),
    11: (-1.7591, 0.022183, -0.015705, 0.0058164, -0.00099042, 8.9635e-05, -4.2321e-06, 8.429e-08),
    12: (-12.574, 0.0048907, -0.0082606, 0.002655, -0.00051157, 5.2724e-05, -2.6558e-06, 5.9631e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.993, 0.437, 1.741),  # 1
    (6.889, 0.047, None),
    (7.058, 0.246, 1.6448),
    (3.213, 0.382, None),
    (-21.443, 0.754, 1.5439),  # 5
    (-4.27, 0.326, None),
    (-3.478, 0.304, 1.6355),
    (-12.097, 0.326, None),
    (3.686, 0.526, 1.741),
    (-26.489, 0.836, None),  # 10
    (-1.505, 0.262, 1.5352),
    (-8.796, 0.35, None),
    (INF, 0.21, 1.5168),
    (INF, 0.165, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10429610B2/table-9")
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
