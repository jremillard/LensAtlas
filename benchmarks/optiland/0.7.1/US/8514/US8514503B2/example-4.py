"""Miniature camera lens, 4 elements, 5.34 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (1.136041, -0.003469813, -0.003579045, -0.04055525, 0.02301843, 0.009422175, -0.01028211, -0.02736041, 0.01515436),
    3: (-11.013252, -0.005423059, -0.01363297, 0.001517046, -0.02236162, -0.002604675, 0.01262554, -0.007996985, -0.006315378),
    4: (0.81891161, -0.01123463, -0.07043483, 0.1112749, -0.006378169, -0.0426819, 0.005795748, 0.04614392, -0.03887421),
    5: (1.8087294, -0.09865248, -0.08980061, 0.1375397, 0.007528984, -0.02898382, -0.005101127, 0.008179798, -0.0007235936),
    6: (-51.032562, -0.1160506, 0.0750999, 0.007681977, -0.01109864, -0.0099033, 0.0008096343, 0.003973495, -0.001243726),
    7: (9.0137761, -0.006484055, -0.01328345, -0.002400589, 0.0009031684, -0.001037525, -0.0004997504, 0.0004010402, -4.682458e-05),
    8: (-9.6085133, 0.02122719, -0.06289173, -0.004451049, 0.002978932, 0.002757855, -0.0005689873, -8.674693e-05, 3.195179e-05),
    9: (-6.2512762, 0.03789786, -0.08028451, 0.0278058, -0.003630846, -0.001229488, 0.0004548244, 8.124924e-05, -4.123905e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.15, None),  # 1
    (2.02, 1.171, 1.542),
    (25.164, 0.85, None),
    (-1.756, 0.601, 1.606),
    (-7.591, 0.104, None),  # 5
    (5.004, 0.997, 1.51),
    (-31.054, 0.16, None),
    (2.016, 0.89, 1.51),
    (1.717, 0.7, None),
    (INF, 0.3, 1.516),  # 10
    (INF, 0.53, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8514503B2/example-4")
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
out["f"] = focal_length(lens)
print(json.dumps(out))
