"""Lithography system of six mirrors, 13.4 nm, NA 0.25, embodiment 2. Optiland 0.7.1.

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
DISTANCE = 567.467393  # of the object

ASPHERES = {  # surface: K, A6, A8, A10, A12
    1: (108.912559, -1.69344e-14, 1.82749e-19, -2.93896e-24, -4.39041e-28),
    2: (-0.359058, -1.2545e-15, -1.72336e-20, -9.5217e-25, 1.51236e-29),
    3: (0.353432, 8.01144e-16, 1.61174e-18, -1.4607e-22, 4.83801e-27),
    4: (0.044131, -3.96133e-16, 1.338e-20, -1.68119e-25, 7.88048e-31),
    5: (8.409102, -1.13242e-14, -6.54658e-18, 4.14867e-22, -4.89932e-26),
    6: (0.087959, 9.19401e-17, 9.59686e-22, -6.71232e-27, 2.73731e-31),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2493.25111, -453.261681, "mirror"),  # 1
    (880.12446, 659.851188, "mirror"),
    (395.90747, -240.149104, "mirror"),
    (549.77133, 810.834096, "mirror"),
    (540.89114, -437.923482, "mirror"),  # 5
    (536.4053, 481.514945, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6188513B1/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
