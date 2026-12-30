"""Miniature camera lens, 7 elements, 1.08 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.054  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (2.086989, 0.00952955, -0.00708916, -0.00309705, 0.00110595, -2.65948e-06, -2.82817e-06, 3.69432e-07),
    4: (-0.657946, -0.0943829, 0.0150038, -0.09755, -0.384638, 0.311568, 0.08673, 0.0),
    5: (-18.38818, 0.471959, -1.00573, 1.33701, -1.03838, 0.050037, 0.191012, 0.0670344),
    6: (15.998948, 0.173906, -0.19502, 1.32372, -2.28886, -2.77134e-11, -2.54484e-12, -2.57489e-13),
    8: (-10.557539, 0.124105, -0.308129, 1.20779, -1.12014, 2.20196e-10, 6.14282e-12, 8.35866e-13),
    9: (0.300612, 0.0979892, 0.0882801, -0.362851, 0.99592, -1.63502e-07, -2.59908e-08, -4.81175e-09),
    10: (12.690451, -0.0271409, -0.104552, 0.0898725, 0.0141061, -0.0980229, 0.0235361, -0.0155101),
    11: (-0.396263, 0.0945953, 0.011563, 6.00382e-05, -0.0310551, 0.0240951, 0.00550832, -0.00434572),
    12: (-3.182824, 0.215358, -0.383576, 0.288585, -0.167401, -0.0425827, 0.0575821, -0.00368409),
    13: (-4.610706, 0.376356, -0.25647, 0.0615895, 0.00775436, -0.00237555, -0.00101668, 0.000639924),
    14: (-3.993978, -0.115322, -0.105481, -0.00247021, 0.0211153, 0.00223811, 0.000456626, -0.000363053),
    15: (-0.926914, -0.21214, -0.016499, 0.0288844, -0.00846471, -0.00106503, -0.00013413, 0.000153325),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.0, 1.516798),  # 1
    (2.49348, 0.5, None),
    (3.225, 0.400485, 1.5441),
    (0.75775, 0.279672, None),
    (1.60354, 0.585104, 1.651),  # 5
    (2.67925, 0.27238, None),
    (INF, 0.1, None),
    (3.75067, 0.58958, 1.5441),
    (-1.08783, 0.100739, None),
    (5.88269, 0.987371, 1.5441),  # 10
    (-0.98767, 0.050034, None),
    (-0.56283, 0.4, 1.651),
    (-1.39395, 0.073515, None),
    (0.86394, 0.388311, 1.5441),
    (1.18641, 0.232998, None),  # 15
    (INF, 0.11, 1.516798),
    (INF, 0.653432, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11614600B2/table-3")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
