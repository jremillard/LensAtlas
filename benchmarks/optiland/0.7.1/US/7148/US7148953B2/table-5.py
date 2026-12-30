"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.16, table 5. Optiland 0.7.1.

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
DISTANCE = 8.0019  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 4.11217e-11, -1.91174e-15, 1.2928e-19, -2.62051e-24),
    10: (0.0, 4.11217e-11, -1.91174e-15, 1.2928e-19, -2.62051e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.619842),  # 1
    (INF, 0.0, None),
    (INF, 95.75, 1.469613),
    (-148.918, 0.0, None),
    (-148.918, 51.5, 1.606691),  # 5
    (-171.126, 0.0, None),
    (-171.126, 103.05, 1.550548),
    (-325.999, 861.761, None),
    (-1200.792, -861.761, "mirror"),
    (-325.999, -103.05, 1.550548),  # 10
    (-171.126, 0.0, None),
    (-171.126, -51.5, 1.606691),
    (-148.918, 0.0, None),
    (-148.918, -95.75, 1.469613),
    (INF, 0.0, None),  # 15
    (INF, -80.0, 1.619842),
    (INF, -8.0019, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7148953B2/table-5")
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
