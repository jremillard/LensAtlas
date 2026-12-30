"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.365, table 8. Optiland 0.7.1.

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
DISTANCE = 11.3509  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 3.29229e-09, 4.47452e-14, 2.30196e-18, -1.82555e-23, 3.71228e-27),
    7: (0.0, 2.56224e-09, 3.75856e-14, 2.25175e-18, -2.22294e-23, 3.60983e-27),
    9: (0.0, 1.58199e-13, 9.40171e-19, 2.63048e-24, 0.0, 0.0),
    11: (0.0, 2.56224e-09, 3.75856e-14, 2.25175e-18, -2.22294e-23, 3.60983e-27),
    12: (0.0, 3.29229e-09, 4.47452e-14, 2.30196e-18, -1.82555e-23, 3.71228e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.627429),  # 1
    (INF, 0.0, None),
    (INF, 51.0, 1.474541),
    (-175.21, 0.0, None),
    (-175.21, 23.0, 1.619289),  # 5
    (-294.442, 6.8644, None),
    (-289.633, 163.0, 1.559597),
    (-321.517, 864.7848, None),
    (-1203.387, -864.7848, "mirror"),
    (-321.517, -163.0, 1.559597),  # 10
    (-289.633, -6.8644, None),
    (-294.442, -23.0, 1.619289),
    (-175.21, 0.0, None),
    (-175.21, -51.0, 1.474541),
    (INF, 0.0, None),  # 15
    (INF, -80.0, 1.627429),
    (INF, -11.3509, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116496B1/embodiment-8")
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
