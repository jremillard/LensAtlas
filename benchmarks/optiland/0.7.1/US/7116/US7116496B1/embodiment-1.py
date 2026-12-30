"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 5.304  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 4.59626e-10, -8.87321e-15, 2.79771e-20, 7.00047e-23, -7.87543e-27),
    6: (0.0, -3.68142e-11, 1.06325e-15, -6.0262e-20, 2.04254e-24, -2.37962e-29),
    7: (0.0, -2.91291e-13, 1.45193e-19, -6.47718e-24, 4.88039e-29, 0.0),
    8: (0.0, -3.68142e-11, 1.06325e-15, -6.0262e-20, 2.04254e-24, -2.37962e-29),
    10: (0.0, 4.59626e-10, -8.87321e-15, 2.79771e-20, 7.00047e-23, -7.87543e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.627429),  # 1
    (INF, 0.0, None),
    (INF, 68.0, 1.474541),
    (-150.394, 1.0, None),
    (-150.417, 184.8479, 1.579311),  # 5
    (-324.61, 860.8484, None),
    (-1200.444, -860.8484, "mirror"),
    (-324.61, -184.8479, 1.579311),
    (-150.417, -1.0, None),
    (-150.394, -68.0, 1.474541),  # 10
    (INF, 0.0, None),
    (INF, -80.0, 1.627429),
    (INF, -5.304, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116496B1/embodiment-1")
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
