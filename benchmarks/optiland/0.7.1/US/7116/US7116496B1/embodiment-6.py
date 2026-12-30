"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 6. Optiland 0.7.1.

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
    4: (0.0, 5.62079e-09, -8.54818e-13, 1.44651e-17, 2.67969e-22, -1.11101e-26),
    5: (0.0, 4.25458e-09, -7.21928e-13, 1.1396e-17, 2.37441e-22, -1.14963e-26),
    9: (0.0, -9.1011e-14, 2.03484e-19, 3.05353e-24, -7.57515e-30, 0.0),
    13: (0.0, 4.25458e-09, -7.21928e-13, 1.1396e-17, 2.37441e-22, -1.14963e-26),
    14: (0.0, 5.62079e-09, -8.54818e-13, 1.44651e-17, 2.67969e-22, -1.11101e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.627429),  # 1
    (INF, 0.0, None),
    (INF, 57.0, 1.535742),
    (-165.827, 1.0, None),
    (-165.329, 159.0, 1.636044),  # 5
    (-331.239, 0.0, None),
    (-331.239, 85.0, 1.535742),
    (-365.061, 814.0015, None),
    (-1207.011, -814.0015, "mirror"),
    (-365.061, -85.0, 1.535742),  # 10
    (-331.239, 0.0, None),
    (-331.239, -159.0, 1.636044),
    (-165.329, -1.0, None),
    (-165.827, -57.0, 1.535742),
    (INF, 0.0, None),  # 15
    (INF, -80.0, 1.627429),
    (INF, -4.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116496B1/embodiment-6")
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
