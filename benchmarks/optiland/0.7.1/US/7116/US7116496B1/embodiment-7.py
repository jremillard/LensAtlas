"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 7. Optiland 0.7.1.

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
    4: (0.0, 5.38198e-09, -1.44457e-12, 1.28028e-16, -7.13994e-21, 1.10289e-25),
    5: (0.0, 3.73814e-09, -1.07614e-12, 9.47977e-17, -5.34396e-21, 8.21139e-26),
    9: (0.0, -6.48814e-13, -4.32686e-20, -7.28682e-24, 4.90634e-29, 0.0),
    13: (0.0, 3.73814e-09, -1.07614e-12, 9.47977e-17, -5.34396e-21, 8.21139e-26),
    14: (0.0, 5.38198e-09, -1.44457e-12, 1.28028e-16, -7.13994e-21, 1.10289e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.627429),  # 1
    (INF, 0.0, None),
    (INF, 71.0, 1.474541),
    (-153.095, 1.0, None),
    (-153.074, 116.0, 1.636044),  # 5
    (-264.195, 0.0, None),
    (-264.195, 65.0, 1.474541),
    (-316.63, 863.0012, None),
    (-1202.214, -863.0012, "mirror"),
    (-316.63, -65.0, 1.474541),  # 10
    (-264.195, 0.0, None),
    (-264.195, -116.0, 1.636044),
    (-153.074, -1.0, None),
    (-153.095, -71.0, 1.474541),
    (INF, 0.0, None),  # 15
    (INF, -80.0, 1.627429),
    (INF, -4.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116496B1/embodiment-7")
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
