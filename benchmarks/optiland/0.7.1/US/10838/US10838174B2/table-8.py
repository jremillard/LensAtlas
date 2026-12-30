"""Miniature camera lens, 6 elements, 3.5287 mm, f/1.9524. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2552, -0.01652, 0.004901, 0.03071, -0.2197, 0.3401, -0.2035, 0.0, 0.0, 0.0),
    2: (45.5178, -0.231, 0.4495, -0.4883, -0.03528, 0.4689, -0.3482, 0.0, 0.0, 0.0),
    3: (38.3069, -0.3076, 0.759, -1.078, 0.8536, -0.3137, 0.0, 0.0, 0.0, 0.0),
    4: (7.3948, -0.1344, -0.02561, 3.026, -16.19, 42.17, -56.13, 30.7, 0.0, 0.0),
    5: (91.5481, -0.08854, -0.6102, 3.395, -16.15, 42.8, -60.56, 35.43, 0.0, 0.0),
    6: (-81.9861, 0.04862, -0.7289, 2.847, -9.71, 18.3, -18.38, 7.859, 0.0, 0.0),
    8: (66.847, -0.1427, 0.3591, -1.232, 2.697, -3.051, 1.848, -0.5724, 0.07038, 0.0),
    9: (10.0, 0.02616, -0.009483, -0.02964, -0.5036, 1.172, -1.322, 0.8253, -0.2637, 0.03336),
    10: (-9.854, -0.009251, 0.3054, -0.4681, 0.2874, -0.08607, 0.008263, 0.003162, -0.001245, 0.0001399),
    11: (2.3655, -0.09087, 0.03937, -0.002034, 0.0007211, -0.0006855, 0.0001303, -5.386e-06, 0.0, 0.0),
    12: (-10.493, -0.1221, 0.04969, -0.001336, -0.02061, 0.01599, -0.005984, 0.001234, -0.0001347, 6.139e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.323, 0.5922, 1.54),  # 1
    (6.3256, 0.0489, None),
    (5.6162, 0.22, 1.66),
    (2.6061, 0.2593, None),
    (23.2371, 0.2738, 1.54),  # 5
    (-7.6511, 0.0638, None),
    (-5.2903, 0.2401, 1.65),
    (-15.8598, 0.326, None),
    (33.1503, 0.58, 1.54),
    (-1.2879, 0.1459, None),  # 10
    (-3.9213, 0.3999, 1.53),
    (1.297, 0.2, None),
    (INF, 0.21, 1.52),
    (INF, 0.590161, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838174B2/table-8")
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
