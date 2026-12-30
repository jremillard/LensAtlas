"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 114.6494  # of the object

ROWS = [  # radius, thickness, index
    (1792.5223, 19.0019, 1.5085507),  # 1
    (-866.1057, 0.005, None),
    (322.7983, 24.9952, 1.5085507),
    (612.9103, 94.9297, None),
    (-365.5172, 20.9984, 1.5085507),  # 5
    (272.002, 26.1477, None),
    (180.1773, 20.9943, 1.5085507),
    (162.6329, 26.7939, None),
    (222.2809, 35.0014, 1.5085507),
    (-382.3895, 0.0034, None),  # 10
    (628.8815, 19.0011, 1.5085507),
    (176.4534, 97.4083, None),
    (1180.4521, 19.0039, 1.5085507),
    (-1466.0, 0.5012, None),
    (165.2104, 19.8943, 1.5085507),  # 15
    (144.1937, 87.6403, None),
    (INF, 85.0, 1.5085507),
    (INF, 85.0, 1.5085507),
    (INF, 0.0, None),
    (INF, 20.0, 1.5085507),  # 20
    (-727.5375, 7.4995, None),
    (-354.6364, -7.4995, "mirror"),
    (-727.5375, -20.0, 1.5085507),
    (INF, 0.0, None),
    (INF, -85.0, 1.5085507),  # 25
    (INF, -85.0, 1.5085507),
    (INF, -1.0, None),
    (-60.0903, -9.5832, 1.5085507),
    (-112.4998, -0.1, None),
    (-59.7906, -4.9017, 1.5085507),  # 30
    (-47.6875, -5.6044, None),
    (-102.4535, -7.511, 1.5085507),
    (602.3941, -1.0, None),
    (388.6705, -19.6132, 1.5085507),
    (578.1068, -0.5, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5241423A/table-2")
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
