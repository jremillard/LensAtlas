"""Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 94.539  # of the object

ROWS = [  # radius, thickness, index
    (5313.04, 42.33, 1.56019),  # 1
    (-329.118, 23.191, None),
    (-454.958, 18.864, 1.50138),
    (272.492, 31.123, None),
    (338.834, 31.042, 1.56019),  # 5
    (-344.186, 0.5, None),
    (229.022, 45.0, 1.56019),
    (184.586, 2.298, None),
    (208.542, 45.0, 1.56019),
    (173.2582, 56.174, None),  # 10
    (-4435.97, 42.86, 1.56019),
    (-244.757, 0.5, None),
    (-288.84, 45.0, 1.50138),
    (233.444, 5.342, None),
    (433.0, 29.121, 1.56019),  # 15
    (268.594, 10.042, None),
    (INF, 170.0, 1.56019),
    (INF, 10.0, None),
    (-623.184, -10.0, "mirror"),
    (INF, -85.0, 1.56019),  # 20
    (INF, 85.0, "mirror"),
    (INF, 20.0, None),
    (INF, 22.917, None),
    (-246.212, 19.407, 1.56019),
    (1018.29, 0.657, None),  # 25
    (1228.97, 32.523, 1.50138),
    (-190.064, 0.5, None),
    (-191.929, 15.0, 1.56019),
    (424.92, 1.933, None),
    (503.632, 37.933, 1.50138),  # 30
    (-260.38, 0.5, None),
    (441.375, 32.753, 1.50138),
    (-563.177, 0.5, None),
    (378.243, 23.321, 1.50138),
    (-13558.17, 0.5, None),  # 35
    (152.386, 44.866, 1.50138),
    (3098.0, 0.5, None),
    (2231.92, 15.006, 1.56019),
    (296.582, 0.533, None),
    (123.151, 38.469, 1.50138),  # 40
    (7856.19, 0.815, None),
    (7240.66, 15.0, 1.56019),
    (74.423, 7.394, None),
    (103.429, 35.012, 1.50138),
    (292.945, 1.711, None),  # 45
    (192.719, 34.643, 1.56019),
    (1452.82, 15.0, None),  # 47
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668672A/table-1-1")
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
