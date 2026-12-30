"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.365, table 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 11.5085  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 3.47004e-09, 7.72901e-14, 1.6275e-18, 9.06117e-23, 2.40527e-27),
    7: (0.0, 2.97392e-09, 7.94839e-14, 1.77849e-18, 9.53056e-23, 2.75133e-27),
    9: (0.0, 6.65017e-13, 1.71571e-18, 3.99957e-24, 0.0, 0.0),
    11: (0.0, 2.97392e-09, 7.94839e-14, 1.77849e-18, 9.53056e-23, 2.75133e-27),
    12: (0.0, 3.47004e-09, 7.72901e-14, 1.6275e-18, 9.06117e-23, 2.40527e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.627429),  # 1
    (INF, 0.0, None),
    (INF, 47.0, 1.535742),
    (-174.629, 0.0, None),
    (-174.629, 41.369, 1.636044),  # 5
    (-335.714, 4.8062, None),
    (-321.463, 186.1886, 1.559597),
    (-353.645, 829.1278, None),
    (-1206.872, -829.1278, "mirror"),
    (-353.645, -186.1886, 1.559597),  # 10
    (-321.463, -4.8062, None),
    (-335.714, -41.369, 1.636044),
    (-174.629, 0.0, None),
    (-174.629, -47.0, 1.535742),
    (INF, 0.0, None),  # 15
    (INF, -80.0, 1.627429),
    (INF, -11.5085, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116496B1/embodiment-9")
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
