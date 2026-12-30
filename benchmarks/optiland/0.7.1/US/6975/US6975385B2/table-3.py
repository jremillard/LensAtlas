"""Lithography system of six mirrors, 13.5 nm, NA 0.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 537.842  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-87.9603, 1.53133e-09, -3.48543e-13, 3.42921e-17, -1.99972e-21, -3.64266e-26, 1.44221e-29, -6.66808e-34),
    2: (-0.1142, 4.11163e-09, 1.61416e-13, 2.72128e-17, -2.16871e-20, 1.19733e-23, -1.89512e-27, -2.1182e-31),
    3: (-0.3071, 4.09715e-10, 7.98901e-16, -2.64411e-20, -8.34208e-25, 2.26571e-30, 3.58302e-34, -3.17613e-39),
    4: (-0.706, 1.82346e-09, 1.87885e-13, 1.87469e-17, -2.10147e-21, -6.71237e-26, 1.29276e-29, -3.67142e-34),
    5: (0.6103, -6.4462e-09, 1.4911e-11, -3.18041e-15, 2.07279e-19, 6.48371e-22, -3.46942e-25, 5.94278e-29),
    6: (0.0031, 4.54351e-12, -1.23324e-16, 1.49354e-20, -2.03237e-24, 1.37369e-28, -4.76734e-33, 6.57963e-38),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1465.55, -243.584, "mirror"),  # 1
    (1500.0, 1050.92, "mirror"),
    (-602.189, -234.849, "mirror"),
    (-1166.99, 237.404, "mirror"),
    (235.677, -401.363, "mirror"),  # 5
    (466.992, 445.363, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6975385B2/table-3")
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
