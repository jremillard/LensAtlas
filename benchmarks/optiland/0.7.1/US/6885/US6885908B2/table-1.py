"""Lithography lens with magnification 3, NA 0.3 at the wafer. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 12.49751  # of the object

ROWS = [  # radius, thickness, index
    (-120.85562, 18.23479, 1.56384),  # 1
    (-70.82037, 12.6789, None),
    (-92.19251, 7.16914, 1.56384),
    (-59.21449, 17.55595, None),
    (-2708.9951, 18.44782, 1.56384),  # 5
    (-132.78761, 6.51286, None),
    (INF, 8.63269, None),
    (173.72702, 17.51225, 1.56384),
    (-238.22683, 12.06856, None),
    (-101.43114, 17.1104, 1.56384),  # 10
    (-203.60368, 15.33085, None),
    (166.15887, 5.69882, 1.56384),
    (-238.28227, 3.88554, None),
    (-81.50201, 6.11086, 1.56384),
    (-78.07944, 6.05381, None),  # 15
    (74.48074, 12.50264, 1.56384),
    (-220.48073, 11.91135, None),
    (-82.31072, 8.0805, 1.56384),
    (275.42052, 19.38991, None),
    (-67.68594, 9.24998, 1.56384),  # 20
    (-210.48779, 7.57457, None),
    (-244.62903, 15.02358, 1.56384),
    (-48.4436, 9.91096, None),
    (69.69555, 8.01551, 1.56384),
    (97.21932, 10.30374, None),  # 25
    (-28.90898, 14.32626, 1.56384),
    (102.56872, 7.92284, None),
    (43.32668, 8.2293, 1.56384),
    (2828.72964, 10.81079, None),
    (243.23452, 16.81079, 1.56384),  # 30
    (39.78134, 24.96409, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6885908B2/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
