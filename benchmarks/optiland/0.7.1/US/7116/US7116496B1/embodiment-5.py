"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 5. Optiland 0.7.1.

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
DISTANCE = 4.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 5.46967e-09, -8.10529e-13, 1.87242e-17, -1.05341e-22, 9.94673e-27),
    5: (0.0, 4.20887e-09, -6.82822e-13, 1.52374e-17, -8.77226e-23, 7.18721e-27),
    9: (0.0, 3.8396e-14, 3.24431e-19, 2.56074e-24, -3.42429e-30, 0.0),
    13: (0.0, 4.20887e-09, -6.82822e-13, 1.52374e-17, -8.77226e-23, 7.18721e-27),
    14: (0.0, 5.46967e-09, -8.10529e-13, 1.87242e-17, -1.05341e-22, 9.94673e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.612609),  # 1
    (INF, 0.0, None),
    (INF, 60.0, 1.535742),
    (-169.0, 1.0, None),
    (-168.308, 159.0, 1.636044),  # 5
    (-328.667, 0.0, None),
    (-328.667, 85.0, 1.474541),
    (-369.295, 811.001, None),
    (-1205.019, -811.001, "mirror"),
    (-369.295, -85.0, 1.474541),  # 10
    (-328.667, 0.0, None),
    (-328.667, -159.0, 1.636044),
    (-168.308, -1.0, None),
    (-169.0, -60.0, 1.535742),
    (INF, 0.0, None),  # 15
    (INF, -80.0, 1.612609),
    (INF, -4.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116496B1/embodiment-5")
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
