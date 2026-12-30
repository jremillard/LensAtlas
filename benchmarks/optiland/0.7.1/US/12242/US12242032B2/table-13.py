"""Miniature camera lens, 7 elements, 4.35 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-3.5715, 0.0005, 0.0011, -0.0181, 0.0025, 0.0107, -0.0084, 0.0026, -0.0003),
    2: (-9.1496, -0.0513, -0.0055, 0.0116, 0.0161, -0.0207, 0.0078, -0.001, 0.0),
    3: (-2.5622, -0.0879, 0.1115, -0.1204, 0.1625, -0.1325, 0.0578, -0.0118, 0.0006),
    4: (-90.0, -0.078, 0.2103, -0.4384, 0.6397, -0.6153, 0.3736, -0.1288, 0.0189),
    5: (0.0, -0.1133, 0.2975, -0.5447, 0.7496, -0.7199, 0.4525, -0.1642, 0.0257),
    6: (4.6946, -0.0705, 0.1434, -0.2144, 0.1998, -0.0956, -0.0142, 0.0399, -0.0137),
    7: (0.0, -0.0972, 0.1221, -0.3303, 0.5457, -0.6222, 0.4555, -0.1995, 0.0405),
    8: (0.0, -0.1596, 0.2027, -0.3281, 0.3412, -0.2472, 0.1212, -0.0385, 0.0064),
    9: (-18.27, -0.0564, -0.0069, 0.0518, -0.0566, 0.0228, -0.0011, -0.0019, 0.0004),
    10: (-15.127, -0.0603, -0.0145, 0.0594, -0.0601, 0.0318, -0.0096, 0.0015, -0.0001),
    11: (0.0, 0.0027, -0.0398, 0.025, -0.0137, 0.005, -0.001, 0.0001, -4e-06),
    12: (-1.1693, 0.1224, -0.1006, 0.0535, -0.0195, 0.005, -0.0008, 8e-05, -3e-06),
    13: (-4.4446, -0.097, -0.0137, 0.0358, -0.0141, 0.0028, -0.0003, 2e-05, -5e-07),
    14: (-8.7431, -0.0906, 0.0342, -0.009, 0.0017, -0.0002, 2e-05, -1e-06, 3e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.182354, 0.332873, 1.546),  # 1
    (1.943873, 0.05, None),
    (1.685732, 0.732159, 1.546),
    (28.37273, 0.05, None),
    (7.153573, 0.22, 1.679),  # 5
    (2.922347, 0.426406, None),
    (46.9146, 0.312126, 1.646),
    (17.58601, 0.26165, None),
    (2.265526, 0.27, 1.646),
    (2.314346, 0.373051, None),  # 10
    (8.518581, 0.607812, 1.546),
    (-1.98711, 0.378187, None),
    (-4.7165, 0.36, 1.546),
    (1.89, 0.145735, None),
    (INF, 0.11, 1.5187),  # 15
    (INF, 0.67, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12242032B2/table-13")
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
