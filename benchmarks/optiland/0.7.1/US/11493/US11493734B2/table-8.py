"""Miniature camera lens, 5 elements, 5.06 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.3375, -0.015314, -0.0057572, -0.09896, 0.62379, -2.0139, 3.6645, -3.8503, 2.1767, -0.51301),
    2: (-23.2632, -0.01434, 0.17818, -1.2312, 5.8997, -17.372, 31.339, -33.318, 18.806, -4.2025),
    3: (-95.0, -0.015584, -0.18745, 3.7079, -23.755, 90.916, -218.97, 323.72, -268.46, 95.676),
    4: (-0.1176, -0.028129, 1.0437, -10.677, 82.882, -403.85, 1232.7, -2288.5, 2361.2, -1037.7),
    5: (-66.528, -0.19182, -0.070279, 1.006, -3.011, 6.1451, -8.3038, 7.0357, -3.4232, 0.73969),
    6: (-37.9486, -0.18511, 0.10365, -0.062049, 0.35503, -0.63808, 0.61038, -0.34438, 0.093411, -0.0054322),
    7: (55.8938, -0.012444, -0.081561, -0.085431, 0.3361, -0.45425, 0.32752, -0.13068, 0.027032, -0.002251),
    8: (5.7725, 0.16934, -0.4327, 0.51794, -0.45014, 0.28292, -0.12338, 0.034718, -0.0055828, 0.00038591),
    9: (-0.1996, 0.30356, -0.9628, 1.0994, -0.66704, 0.24309, -0.055201, 0.0076901, -0.00060438, 2.0595e-05),
    10: (-10.6939, 0.060997, -0.42124, 0.42446, -0.21383, 0.06435, -0.012171, 0.001426, -9.4739e-05, 2.7252e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3683, 0.6897, 1.55),  # 1
    (8.1162, 0.2438, None),
    (34.5279, 0.22, 1.67),
    (3.0172, 0.4076, None),
    (18.2654, 0.22, 1.55),  # 5
    (18.291, 0.7848, None),
    (12.497, 0.6524, 1.67),
    (-9.4884, 0.4207, None),
    (-2.607, 0.32, 1.54),
    (10.6938, 0.8611, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11493734B2/table-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
