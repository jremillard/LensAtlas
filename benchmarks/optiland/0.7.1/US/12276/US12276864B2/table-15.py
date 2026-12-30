"""Miniature camera lens, 6 elements, 7.5 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.761, 0.03395, -0.01105, 0.0339, -0.05598, 0.05837, -0.03817, 0.01519, -0.00336, 0.00031),
    2: (-8.3, -0.1112, 0.2928, -0.4465, 0.5126, -0.4341, 0.2471, -0.08749, 0.01731, -0.00146),
    3: (-14.48, -0.1962, 0.5423, -0.8739, 1.069, -0.9498, 0.5525, -0.1894, 0.03301, -0.00201),
    4: (5.517, -0.1258, 0.4581, -1.167, 2.55, -4.033, 4.348, -3.068, 1.282, -0.2386),
    5: (-14.48, -0.0596, 0.1886, -0.7106, 1.984, -3.337, 3.465, -2.275, 0.9028, -0.1698),
    6: (-13.13, -0.05014, 0.1372, -0.4954, 1.344, -2.008, 1.52, -0.3998, -0.1301, 0.07019),
    7: (-8.059, -0.291, 0.02691, 0.8283, -3.073, 6.655, -8.803, 6.84, -2.845, 0.4782),
    8: (-8.407, -0.2035, 0.1837, 0.06819, -0.5157, 1.135, -1.412, 1.021, -0.4057, 0.06916),
    9: (0.3466, -0.03125, 0.00692, 0.06165, -0.2262, 0.3098, -0.2266, 0.0977, -0.02383, 0.00254),
    10: (0.4897, -0.08946, 0.01695, 0.1586, -0.4225, 0.471, -0.2842, 0.09907, -0.01902, 0.00157),
    11: (3.267, -0.1689, 0.1108, -0.1871, 0.2304, -0.1496, 0.05928, -0.01568, 0.00265, -0.00021),
    12: (-0.3336, -0.1107, 0.09094, -0.2477, 0.3717, -0.2895, 0.1298, -0.03421, 0.00495, -0.0003),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.865, 1.239, 1.54),  # 1
    (-21.523, 0.093, None),
    (-1000.0, 0.23, 1.66),
    (5.043, 0.237, None),
    (10.478, 0.23, 1.64),  # 5
    (6.432, 1.154, None),
    (20.415, 0.318, 1.54),
    (2.524, 1.013, None),
    (-7.599, 0.612, 1.64),
    (-4.701, 0.047, None),  # 10
    (-6.973, 0.387, 1.54),
    (-16.581, 0.38, None),
    (INF, 0.11, None),
    (INF, 0.35, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12276864B2/table-15")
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
