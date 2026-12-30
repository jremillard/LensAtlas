"""Miniature camera lens, 5 elements, 3.49 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-7.176, 0.26946, -0.41326, 0.6084, -0.95835, 1.1465, -0.95043, 0.37043, 0.0, 0.0),
    2: (-8.4355, 0.098398, -0.21966, -0.027822, 0.41105, -0.96568, 0.94958, -0.2659, 0.0, 0.0),
    3: (-16.5379, 0.093125, -0.26333, -0.027208, 0.76995, -2.2043, 2.7197, -1.1124, 0.0, 0.0),
    4: (-87.6338, -0.16986, 0.020811, 0.2986, -1.1343, 1.7134, -1.1246, 0.2731, 0.0, 0.0),
    5: (10.5087, -0.1147, 0.051097, 0.087926, -0.081169, -0.29758, 0.58355, -0.33647, 0.0, 0.0),
    6: (-10.6291, 0.14664, -0.24917, 0.65223, -1.1319, 1.2473, -0.7973, 0.21226, 0.0, 0.0),
    7: (13.3405, 0.1389, -0.46188, 1.1752, -3.1455, 6.1908, -8.27, 6.9853, -3.3652, 0.69914),
    8: (-99.0, -0.132, 0.31629, -0.4837, 0.41603, -0.22077, 0.071604, -0.013143, 0.0011065, -1.6863e-05),
    9: (-4.8914, -0.32273, 0.30593, -0.26262, 0.15424, -0.055618, 0.012295, -0.0016372, 0.00012109, -3.8348e-06),
    10: (-2.1508, -0.32313, 0.27873, -0.18557, 0.086703, -0.027768, 0.005914, -0.00079065, 5.9498e-05, -1.9122e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.4178, 0.356, 1.54),  # 1
    (1.8031, 0.2462, None),
    (2.2897, 0.553, 1.54),
    (-11.6042, 0.03, None),
    (4.0327, 0.2343, 1.66),  # 5
    (2.3205, 0.541, None),
    (-5.8707, 0.7216, 1.64),
    (-5.4995, 0.031, None),
    (1.358, 0.4565, 1.54),
    (1.0162, 0.4931, None),  # 10
    (INF, 0.21, 1.52),
    (INF, 0.4072, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11402611B2/embodiment-10")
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
