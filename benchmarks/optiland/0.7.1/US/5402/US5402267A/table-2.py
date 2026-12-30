"""Lithography lens with a concave mirror, 248 nm, NA 0.58, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 76.573  # of the object

ROWS = [  # radius, thickness, index
    (655.39, 25.0, 1.5085),  # 1
    (-521.224, 208.105, None),
    (169.298, 46.0, 1.5085),
    (-390.848, 4.045, None),
    (-1145.232, 16.0, 1.5085),  # 5
    (154.665, 58.096, None),
    (-121.813, 14.5, 1.5085),
    (-336.481, 71.245, None),
    (718.374, 43.0, 1.5085),
    (-174.236, 20.956, None),  # 10
    (-147.053, 16.0, 1.5085),
    (-244.332, 2.0, None),
    (INF, 157.0, 1.5085),
    (INF, 12.0, None),
    (-314.137, -12.0, "mirror"),  # 15
    (INF, -78.725, 1.5085),
    (INF, 78.725, "mirror"),
    (INF, 5.265, None),
    (-264.219, 7.8, 1.5085),
    (-432.367, 0.5, None),  # 20
    (115.928, 11.1, 1.5085),
    (520.023, 0.5, None),
    (89.5, 9.456, 1.5085),
    (152.687, 0.788, None),
    (90.92, 13.426, 1.5085),  # 25
    (57.021, 4.05, None),
    (87.592, 9.819, 1.5085),
    (-3229.501, 5.0, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5402267A/table-2")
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
