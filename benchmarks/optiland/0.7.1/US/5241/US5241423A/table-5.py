"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it
DISTANCE = 3.2  # of the object

ROWS = [  # radius, thickness, index
    (123.3741, 15.0029, 1.5085507),  # 1
    (407.9745, 0.5025, None),
    (247.922, 25.9982, 1.5085507),
    (-301.6128, 10.0065, None),
    (-77.1852, 20.9961, 1.5085507),  # 5
    (-72.9392, 6.8449, None),
    (114.6524, 9.5051, 1.5085507),
    (89.3922, 11.347, None),
    (-60.3066, 9.506, 1.5085507),
    (-86.8179, 41.2581, None),  # 10
    (234.3202, 15.0019, 1.5085507),
    (194.5769, 3.0012, None),
    (79.4623, 15.0042, 1.5085507),
    (61.2837, 15.0058, None),
    (INF, 35.0, 1.5085507),  # 15
    (INF, 35.0, 1.5085507),
    (INF, 5.0056, None),
    (-179.4187, 10.0012, 1.5085507),
    (-158.6218, -10.0012, "mirror"),
    (-179.4187, -5.0056, None),  # 20
    (INF, -35.0, 1.5085507),
    (INF, -35.0, 1.5085507),
    (INF, -0.9026, None),
    (-52.4412, -9.5028, 1.5085507),
    (-921.1127, -0.4015, None),  # 25
    (-85.1741, -8.3991, 1.5085507),
    (-357.8853, -2.0022, None),
    (-87.1228, -2.9024, 1.5085507),
    (3505.0, -0.5, None),
    (483.0228, -24.2156, 1.5085507),  # 30
    (-429.6715, -0.1903, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5241423A/table-5")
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
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
