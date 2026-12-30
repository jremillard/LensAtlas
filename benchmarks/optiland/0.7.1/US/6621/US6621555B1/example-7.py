"""Lithography lens for 193 nm, NA 0.65, example 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 70.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.3466662, 1.433507e-07, -2.133046e-12, 5.836183e-17),
    2: (2.0, 7.959536e-08, -3.744211e-12, -1.133348e-16),
    5: (1.004511, -1.573887e-07, -6.45696e-12, 8.518749e-16),
    6: (-0.6754456, -1.134021e-07, 2.106544e-11, -3.105587e-16),
    11: (1.323098, -1.22729e-08, 1.434144e-13, -4.525546e-18),
    12: (0.1664589, -1.227018e-09, 1.626884e-13, -1.920513e-18),
    15: (-2.0, -5.08576e-08, 4.13914e-12, -8.157887e-17),
    16: (0.9336532, -2.144321e-08, -9.87878e-14, -1.742585e-17),
    21: (-0.3149396, -2.740179e-09, -2.12486e-13, 5.859505e-18),
    22: (-0.4067584, 9.667551e-09, 2.056572e-14, 4.774158e-18),
    25: (-0.2121815, -5.135833e-08, -3.003067e-12, -5.838412e-18),
    26: (0.1283433, -8.510284e-08, 6.42923e-12, -1.84762e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (208.834, 40.0, 1.5602),  # 1
    (-2204.367, 48.301, None),
    (117.104, 40.0, 1.5602),
    (136.645, 23.945, None),
    (-141.268, 10.0, 1.5602),  # 5
    (153.903, 29.127, None),
    (-86.471, 22.693, 1.5602),
    (-2380.713, 74.228, None),
    (13169.64, 54.046, 1.5602),
    (-197.958, 3.0, None),  # 10
    (1153.12, 50.098, 1.5602),
    (-272.743, 3.0, None),
    (164.261, 55.052, 1.5602),
    (695.66, 65.937, None),
    (-792.673, 18.178, 1.5602),  # 15
    (163.351, 43.522, None),
    (-154.77, 10.0, 1.5602),
    (465.852, 70.283, None),
    (1313.769, 39.444, 1.5602),
    (-230.952, 3.401, None),  # 20
    (230.618, 41.629, 1.5602),
    (-1095.767, 4.457, None),
    (162.697, 36.856, 1.5602),
    (521.931, 56.084, None),
    (126.48, 36.438, 1.5602),  # 25
    (394.895, 50.281, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621555B1/example-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
