"""Lithography lens for 248.4 nm, 5 times smaller. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 100.0  # of the object

ROWS = [  # radius, thickness, index
    (223.62115, 15.0, 1.52113),  # 1
    (-3002.34716, 198.58486, None),
    (447.09682, 8.0, 1.52113),
    (120.41202, 6.85, None),
    (1361.15326, 8.0, 1.52113),  # 5
    (116.03892, 60.0, None),
    (233.10252, 24.0, 1.52113),
    (-194.78245, 1.0, None),
    (183.54325, 20.0, 1.52113),
    (-539.4599, 30.0, None),  # 10
    (68.35126, 27.0, 1.52113),
    (49.48403, 55.0, None),
    (-74.3818, 12.0, 1.52113),
    (121.20157, 30.0, None),
    (-36.94984, 20.0, 1.52113),  # 15
    (-53.05412, 1.0, None),
    (-664.38932, 18.0, 1.52113),
    (-89.10035, 1.0, None),
    (358.30545, 16.5, 1.52113),
    (-215.2059, 1.0, None),  # 20
    (122.34875, 18.5, 1.52113),
    (608.00265, 1.0, None),
    (68.11099, 20.0, 1.52113),
    (103.07287, 73.1419, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5105075A/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
