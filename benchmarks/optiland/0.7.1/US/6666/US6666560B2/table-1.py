"""Lithography system of five mirrors, 13.4 nm, NA 0.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 902.154193  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (13.698174, -9.80142e-13, 5.05963e-18),
    2: (-0.598169, -9.39052e-11, -2.73338e-17),
    3: (0.018346, -9.63953e-15, 4.92903e-21),
    4: (8.742637, 4.15121e-12, 9.61766e-18),
    5: (0.587487, 1.46782e-11, 9.59098e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5915.34525, -800.0, "mirror"),  # 1
    (-996.75482, 1616.391833, "mirror"),
    (-2431.7408, -2000.0, "mirror"),
    (-1764.65336, 503.406661, "mirror"),
    (-1010.36328, -552.846727, "mirror"),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6666560B2/table-1")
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
