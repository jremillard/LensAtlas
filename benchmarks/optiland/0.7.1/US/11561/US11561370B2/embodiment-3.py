"""Miniature camera lens, 4 elements, 2.24 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.15861, 0.348647, 1.11979, -10.643, 37.8249, -56.8448, 7.34951),
    3: (-11.2053, -0.1963, -0.16496, -4.26903, 10.6562, -25.796, 14.2097),
    4: (22.0287, -0.605471, -0.693379, -1.19606, -9.87553, 48.3148, -18.4982),
    5: (10.5054, -0.178057, -0.908795, 2.74587, -8.91092, 19.6838, -11.4719),
    6: (-22.0688, 0.139338, -0.112771, 0.927513, -3.53807, 5.77991, -3.58607),
    7: (-0.838824, 0.556899, -0.786932, 1.77561, 0.0482282, -2.30401, 1.20945),
    8: (3.74912, -0.577876, 0.691069, -0.572752, 0.369613, -0.147509, 0.0244073),
    9: (-5.16702, -0.333222, 0.362537, -0.283508, 0.133009, -0.0340362, 0.00358926),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.146370443, None),  # 1
    (1.04389493888, 0.418022841, 1.5445),
    (4.10074677056, 0.23534438, None),
    (-2.95151209224, 0.277674914, 1.6613),
    (-26.1365401952, 0.190497209, None),  # 5
    (-3.00680503161, 0.445410079, 1.5445),
    (-0.686000561359, 0.270250457, None),
    (4.81815485095, 0.30232429, 1.5445),
    (0.733241118107, 0.488520207, None),
    (INF, 0.21, 1.518),  # 10
    (INF, 0.12028083, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11561370B2/embodiment-3")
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
