"""Miniature camera lens, 7 elements, 4.07 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.3198, -0.01749, 0.010545, -0.10366, 0.22802, -0.30883, 0.26334, -0.13341, 0.036497, -0.00417),
    3: (0.3507, 0.042431, -0.22165, 0.083299, 0.49982, -1.0137, 0.98657, -0.54774, 0.16482, -0.02099),
    4: (0.7328, 0.073633, -0.16729, -0.14182, 1.169, -2.2504, 2.4232, -1.5687, 0.56893, -0.08911),
    5: (-2.5928, -0.03318, 0.035466, -0.09537, 0.15626, -0.01441, -0.2918, 0.41315, -0.23789, 0.050227),
    6: (-5.7902, -0.08375, 0.054946, 0.02595, -0.19154, 0.69399, -1.2893, 1.2837, -0.6586, 0.1355),
    7: (-0.5563, -0.06506, 0.022914, 0.12903, -0.39012, 0.89145, -1.3321, 1.2068, -0.58914, 0.118),
    8: (99.0, -0.03562, 0.057507, -0.43162, 1.4646, -3.2674, 4.6581, -4.0417, 1.9432, -0.39304),
    9: (-53.4428, -0.12804, 0.047398, 0.090884, -0.42667, 0.46321, -0.14939, -0.03112, 0.015066, 0.002769),
    10: (47.7938, -0.22238, 0.2647, -0.82142, 2.3422, -4.5433, 5.2801, -3.5373, 1.2694, -0.19132),
    11: (96.8064, -0.15638, 0.12202, -0.29636, 0.69773, -1.0458, 0.92713, -0.47471, 0.13019, -0.0148),
    12: (97.6891, -0.04364, -0.06077, 0.0236, 0.0115, 0.004593, -0.03205, 0.025525, -0.00779, 0.000839),
    13: (-5.8047, -0.02239, -0.09744, 0.1351, -0.12673, 0.088843, -0.03851, 0.009569, -0.00126, 6.82e-05),
    14: (-1.3439, -0.15116, 0.038773, 0.009552, -0.00021, -0.00307, 0.001211, -0.00021, 1.8e-05, -6.2e-07),
    15: (-10.17, -0.13486, 0.095105, -0.05475, 0.023155, -0.00694, 0.00141, -0.00018, 1.36e-05, -4.4e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.3588, None),  # 1
    (2.0, 0.3995, 1.55),
    (3.0698, 0.03, None),
    (2.6408, 0.6462, 1.55),
    (23.6274, 0.0037, None),  # 5
    (2.9504, 0.22, 1.67),
    (1.9403, 0.3217, None),
    (-8227.28, 0.4556, 1.55),
    (-27.3498, 0.0914, None),
    (14.1892, 0.3188, 1.67),  # 10
    (17.8203, 0.3032, None),
    (-18.5713, 0.6374, 1.55),
    (-1.3792, 0.2816, None),
    (-3.5576, 0.3, 1.54),
    (1.5262, 0.2914, None),  # 15
    (INF, 0.21, 1.52),
    (INF, 0.4785, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10983311B2/table-16")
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
