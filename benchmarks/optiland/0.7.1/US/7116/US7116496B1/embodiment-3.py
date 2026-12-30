"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.26, table 3. Optiland 0.7.1.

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
DISTANCE = 6.218  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 6.52825e-10, -4.79971e-15, 9.86679e-20, -4.48678e-24),
    6: (0.0, -8.98727e-11, 8.71383e-16, -1.79763e-20, 7.53375e-26),
    8: (0.0, -8.98727e-11, 8.71383e-16, -1.79763e-20, 7.53375e-26),
    10: (0.0, 6.52825e-10, -4.79971e-15, 9.86679e-20, -4.48678e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.627429),  # 1
    (INF, 0.0, None),
    (INF, 96.0, 1.474541),
    (-167.38, 1.0, None),
    (-166.578, 160.0, 1.602174),  # 5
    (-323.08, 856.7836, None),
    (-1202.81, -856.7836, "mirror"),
    (-323.08, -160.0, 1.602174),
    (-166.578, -1.0, None),
    (-167.38, -96.0, 1.474541),  # 10
    (INF, 0.0, None),
    (INF, -80.0, 1.627429),
    (INF, -6.218, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116496B1/embodiment-3")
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
