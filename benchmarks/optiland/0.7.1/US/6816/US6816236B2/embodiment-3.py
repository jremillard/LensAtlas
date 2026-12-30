"""Lithography lens for 1:1 copies, 405 nm, f 1500, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4047  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 192.384  # of the object

ROWS = [  # radius, thickness, index
    (354.641, 22.81, 1.52975),  # 1
    (-253.815, 9.199, None),
    (215.696, 14.682, 1.52975),
    (693.662, 46.926, None),
    (-1496.025, 21.334, 1.49898),  # 5
    (480.589, 12.982, None),
    (51.578, 14.332, 1.49898),
    (160.571, 2.99, None),
    (44.86, 15.34, 1.50726),
    (149.013, 1.066, None),  # 10
    (238.468, 3.965, 1.63776),
    (28.481, 26.197, None),
    (INF, 26.197, None),
    (-28.481, 3.965, 1.63776),
    (-238.468, 1.066, None),  # 15
    (-149.013, 15.34, 1.50726),
    (-44.86, 2.99, None),
    (-160.571, 14.332, 1.49898),
    (-51.578, 12.982, None),
    (-480.589, 21.334, 1.49898),  # 20
    (1496.025, 46.926, None),
    (-693.662, 14.682, 1.52975),
    (-215.696, 9.199, None),
    (253.815, 22.81, 1.52975),
    (-354.641, 192.384, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6816236B2/embodiment-3")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
