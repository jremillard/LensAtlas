"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.2, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4047  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 4.6157  # of the object

ROWS = [  # radius, thickness, index
    (INF, 50.0, 1.619842),  # 1
    (INF, 0.0, None),
    (INF, 29.0446, 1.469613),
    (-90.043, 0.0, None),
    (-90.043, 137.1307, 1.550548),  # 5
    (-215.953, 579.2098, None),
    (-799.517, -579.2098, "mirror"),
    (-215.953, -137.1307, 1.550548),
    (-90.043, 0.0, None),
    (-90.043, -29.0446, 1.469613),  # 10
    (INF, 0.0, None),
    (INF, -50.0, 1.619842),
    (INF, -4.6157, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7148953B2/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
