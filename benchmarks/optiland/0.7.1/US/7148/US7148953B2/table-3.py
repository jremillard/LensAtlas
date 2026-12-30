"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.25, table 3. Optiland 0.7.1.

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
DISTANCE = 3.7166  # of the object

ROWS = [  # radius, thickness, index
    (INF, 58.0, 1.572767),  # 1
    (INF, 0.0, None),
    (INF, 36.8922, 1.469613),
    (-93.765, 0.0, None),
    (-93.765, 55.7167, 1.569096),  # 5
    (-222.004, 0.0, None),
    (-222.004, 62.8024, 1.590643),
    (-212.509, 582.8725, None),
    (-800.247, -582.8725, "mirror"),
    (-212.509, -62.8024, 1.590643),  # 10
    (-222.004, 0.0, None),
    (-222.004, -55.7167, 1.569096),
    (-93.765, 0.0, None),
    (-93.765, -36.8922, 1.469613),
    (INF, 0.0, None),  # 15
    (INF, -58.0, 1.572767),
    (INF, -3.7166, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7148953B2/table-3")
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
