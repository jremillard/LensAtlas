"""Lithography system of mirrors, 157.6 nm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 263.4565  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.30448e-09, 1.13165e-13, -1.39325e-18, 6.71757e-23, -1.78015e-28, 0.0),
    3: (0.0, -9.00367e-12, -1.70544e-15, 2.22076e-19, -2.01303e-23, 7.12282e-28, 0.0),
    4: (0.0, -6.84682e-10, 2.67262e-14, 2.74126e-19, 8.28256e-24, -9.54339e-28, 0.0),
    5: (0.0, -2.0886e-10, 1.31172e-15, 1.84845e-20, -4.08467e-25, 2.36681e-30, 0.0),
    6: (0.0, -7.33327e-11, 6.71066e-16, 1.15484e-21, -3.80746e-26, 2.79655e-31, 0.0),
    7: (0.0, -5.25543e-09, -3.16151e-12, -2.6206e-16, -3.35651e-20, -2.91797e-24, 0.0),
    8: (0.0, 1.4436e-11, -2.14462e-16, -1.67798e-21, 9.06834e-27, -7.63759e-32, 2.25607e-37),
    9: (0.0, 2.77031e-09, 1.70548e-14, 1.37306e-19, 1.89384e-24, -5.47709e-33, 7.47324e-34),
    10: (0.0, 6.51659e-11, 2.1353e-16, 5.23678e-22, 1.82979e-27, -1.14243e-33, 3.10978e-38),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2479.0687, 40.0, 1.559238),  # 1
    (-383.545, 565.2289, None),
    (-887.4658, -439.023, "mirror"),
    (-2841.337, 722.7922, "mirror"),
    (-2891.3039, -379.5252, "mirror"),  # 5
    (1110.0721, 586.4748, "mirror"),
    (227.0279, -349.3936, "mirror"),
    (501.9045, 1126.2184, "mirror"),
    (1840.0726, -501.4568, "mirror"),
    (643.9023, 513.4757, "mirror"),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6750948B2/embodiment-3")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
