"""Lithography system of mirrors, 13.4 nm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 229.7827  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -3.77519e-09, 4.73841e-13, -1.29002e-16, 2.36639e-20, -2.61697e-24, 1.61937e-28, -4.29843e-33),
    2: (0.0, 1.61875e-09, 5.62543e-13, -4.90434e-17, 5.45619e-20, -2.48455e-23, 5.68776e-27, -5.27294e-31),
    3: (0.0, -5.74815e-08, 6.88376e-12, 2.0096e-15, -2.96733e-17, 1.11935e-19, -2.18345e-22, 1.82877e-25),
    4: (0.0, -4.61168e-10, -2.64132e-15, -2.21826e-20, 2.49734e-25, -2.31176e-29, 8.13793e-34, -1.29461e-38),
    5: (0.0, 2.15021e-09, 9.30299e-15, 6.80563e-20, 1.03608e-24, -5.84e-29, 3.81817e-33, -9.15374e-38),
    6: (0.0, 4.67711e-11, 8.24334e-17, 1.57264e-22, -2.45315e-29, 6.27355e-33, -6.45388e-38, 3.10016e-43),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-490.6822, -81.8895, "mirror"),  # 1
    (-952.9808, 101.1397, "mirror"),
    (232.5288, -212.2304, "mirror"),
    (370.8704, 1218.4117, "mirror"),
    (1853.2366, -616.013, "mirror"),  # 5
    (778.9512, 626.013, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6750948B2/embodiment-1")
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
