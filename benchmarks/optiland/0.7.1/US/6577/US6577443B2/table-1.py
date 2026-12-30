"""Lithography system of four mirrors, 13 nm, NA 0.1, table 1. Optiland 0.7.1.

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
DISTANCE = 480.649  # of the object

ASPHERES = {  # surface: K, A6, A8
    1: (-4.643893, -6.97355e-15, 7.87388e-20),
    2: (-0.232793, -5.35926e-17, 3.35875e-23),
    3: (3.006678, 3.76117e-13, -1.43488e-15),
    4: (0.289323, 8.76473e-15, -5.59142e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (707.3636556554, -380.421, "mirror"),  # 1
    (881.9119851839, 1176.606, "mirror"),
    (248.4718978284, -117.968, "mirror"),
    (237.1803994118, 209.488, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6577443B2/table-1")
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
