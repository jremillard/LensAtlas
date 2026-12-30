"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.6. Optiland 0.7.1.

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
DISTANCE = 115.0  # of the object

ROWS = [  # radius, thickness, index
    (370.2948, 30.0, 1.5085507),  # 1
    (-196.6212, 2.0, None),
    (-195.9992, 21.0, 1.5085507),
    (281.8649, 104.0, None),
    (-111.9241, 21.0, 1.5085507),  # 5
    (-100.9789, 7.5, None),
    (-97.6046, 21.0, 1.5085507),
    (-189.1799, 2.0, None),
    (-649.7924, 34.0, 1.5085507),
    (-159.9606, 104.0, None),  # 10
    (3078.1555, 28.0, 1.5085507),
    (-455.0276, 12.0, None),
    (-238.3554, 19.0, 1.5085507),
    (-407.0824, 2.0, None),
    (204.3396, 18.0, 1.5085507),  # 15
    (170.3065, 53.0, None),
    (INF, 85.0, 1.5085507),
    (INF, 85.0, 1.5085507),
    (INF, 0.0, None),
    (INF, 20.0, 1.5085507),  # 20
    (-825.0556, 7.5, None),
    (-383.2405, -7.5, "mirror"),
    (-825.0556, -20.0, 1.5085507),
    (INF, 0.0, None),
    (INF, -85.0, 1.5085507),  # 25
    (INF, -85.0, 1.5085507),
    (INF, -1.0, None),
    (-56.5102, -12.0, 1.5085507),
    (-387.1705, -0.25, None),
    (-229.1068, -5.0, 1.5085507),  # 30
    (-44.8281, -6.2, None),
    (-46.1373, -7.5, 1.5085507),
    (-52.1721, -2.0, None),
    (-64.1946, -19.6, 1.5085507),
    (-526.9378, -0.5991, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5241423A/table-3")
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
