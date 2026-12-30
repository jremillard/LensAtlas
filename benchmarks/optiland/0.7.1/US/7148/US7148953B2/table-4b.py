"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.4, table 4B. Optiland 0.7.1.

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
DISTANCE = 3.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 2.47539e-14, 1.58381e-18, -7.24502e-24, 1.04881e-28),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 50.0, 1.555277),  # 1
    (INF, 0.0, None),
    (INF, 49.75, 1.469613),
    (-100.736, 0.0, None),
    (-100.736, 81.055, 1.550548),  # 5
    (-196.221, 0.0, None),
    (-196.221, 58.0, 1.606691),
    (-239.346, 658.1974, None),
    (-900.012, -658.1974, "mirror"),
    (-239.346, -58.0, 1.606691),  # 10
    (-196.221, 0.0, None),
    (-196.221, -81.055, 1.550548),
    (-100.736, 0.0, None),
    (-100.736, -49.75, 1.469613),
    (INF, 0.0, None),  # 15
    (INF, -50.0, 1.555277),
    (INF, -3.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7148953B2/table-4b")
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
