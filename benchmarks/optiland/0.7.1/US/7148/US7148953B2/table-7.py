"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.4, table 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4047  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 4.2347  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.50626e-12, -3.53983e-19, -7.98769e-24, 1.0354e-28),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 85.0, 1.605292),  # 1
    (INF, 0.0, None),
    (INF, 27.5, 1.476243),
    (-104.213, 0.0, None),
    (-104.213, 74.0, 1.569049),  # 5
    (-182.614, 2.5, None),
    (-172.827, 55.9368, 1.606668),
    (-222.705, 650.829, None),
    (-900.612, -650.829, "mirror"),
    (-222.705, -55.9368, 1.606668),  # 10
    (-172.827, -2.5, None),
    (-182.614, -74.0, 1.569049),
    (-104.213, 0.0, None),
    (-104.213, -27.5, 1.476243),
    (INF, 0.0, None),  # 15
    (INF, -85.0, 1.605292),
    (INF, -4.2347, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7148953B2/table-7")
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
