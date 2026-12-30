"""Lithography system of four mirrors, 13.4 nm, NA 0.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 726.688  # of the object

ASPHERES = {  # surface: K, A6, A8, A10
    1: (-13.4707, 9.01583e-16, -5.05445e-20, 3.95161e-25),
    2: (-0.5174, -2.8212e-17, -1.39503e-21, 7.55667e-27),
    3: (0.4079, 4.38938e-15, 0.0, 0.0),
    4: (0.1556, 3.89015e-16, -1.10815e-20, 4.03012e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1824.0, -631.705, "mirror"),  # 1
    (1023.6, 530.859078, "mirror"),
    (368.175, -218.256865, "mirror"),
    (439.834, 382.841399, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6226346B1/embodiment-2")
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
