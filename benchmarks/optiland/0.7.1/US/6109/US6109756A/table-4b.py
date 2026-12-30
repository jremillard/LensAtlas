"""Lithography system of four mirrors, 13.4 nm, embodiment 4. Optiland 0.7.1.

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
DISTANCE = 869.53113  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (13.089322, 1.27693e-09, 2.05777e-14, -1.98839e-19, 6.22395e-24),
    2: (0.0, -8.03869e-10, 1.41387e-14, -9.00942e-19, 2.24193e-23),
    3: (1.782655, 8.26238e-10, 1.16059e-13, -4.26916e-17, 9.28237e-21),
    5: (0.163145, -3.88006e-11, -1.05721e-16, 3.17343e-21, -1.23072e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-991.30343, -106.493198, "mirror"),  # 1
    (INF, 178.870735, "mirror"),
    (352.78285, -142.50534, "mirror"),
    (INF, -266.696202, None),
    (535.95966, 465.96253, "mirror"),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6109756A/table-4b")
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
