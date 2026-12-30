"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.26, table 2. Optiland 0.7.1.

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
DISTANCE = 4.1391  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.60684e-10, -1.35154e-14, 5.07503e-19, -6.06762e-23),
    6: (0.0, -1.89903e-11, 7.27523e-16, -2.41462e-21, -7.65323e-26),
    7: (0.0, -5.58053e-13, -7.98974e-19, 1.54865e-23, -1.37639e-28),
    8: (0.0, -1.89903e-11, 7.27523e-16, -2.41462e-21, -7.65323e-26),
    10: (0.0, 3.60684e-10, -1.35154e-14, 5.07503e-19, -6.06762e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.627429),  # 1
    (INF, 0.0, None),
    (INF, 81.0, 1.474541),
    (-157.59, 1.0, None),
    (-157.192, 179.5, 1.579311),  # 5
    (-327.055, 854.3609, None),
    (-1201.392, -854.3609, "mirror"),
    (-327.055, -179.5, 1.579311),
    (-157.192, -1.0, None),
    (-157.59, -81.0, 1.474541),  # 10
    (INF, 0.0, None),
    (INF, -80.0, 1.627429),
    (INF, -4.1391, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116496B1/embodiment-2")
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
