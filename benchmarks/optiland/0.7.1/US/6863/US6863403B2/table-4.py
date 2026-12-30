"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 193.3 nm, table 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 3.5  # of the object

ROWS = [  # radius, thickness, index
    (INF, 34.0, 1.501436),  # 1
    (INF, 0.0, None),
    (INF, 43.9936, 1.501436),
    (-137.984, 5.7288, None),
    (-116.193, 77.8, 1.560289),  # 5
    (-158.614, 13.8279, None),
    (-1852.115, 38.0, 1.501436),
    (-515.57, 1.5, None),
    (-3516.377, 38.0, 1.560289),
    (3090.388, 293.6497, None),  # 10
    (-543.13, -293.6497, "mirror"),
    (3090.388, -38.0, 1.560289),
    (-3516.377, -1.5, None),
    (-515.57, -38.0, 1.501436),
    (-1852.115, -13.8279, None),  # 15
    (-158.614, -77.8, 1.560289),
    (-116.193, -5.7288, None),
    (-137.984, -43.9936, 1.501436),
    (INF, 0.0, None),
    (INF, -34.0, 1.501436),  # 20
    (INF, -3.5, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6863403B2/table-4")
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
