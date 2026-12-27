"""US9989741B1/embodiment-5: camera lens, 5 elements, 10.68 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.68 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.419, None),  # 1: stop
    (3.982, 1.991, (1.545, 56.1)),
    (-7.313, 0.178, None),
    (-3.802, 1.914, (1.639, 23.3)),
    (-11.657, 0.05, None),  # 5
    (15.02, 0.445, (1.544, 56)),
    (21.022, 0.05, None),
    (3.072, 0.729, (1.614, 26)),
    (2.798, 0.353, None),
    (INF, 0.506, None),  # 10
    (-15.846, 0.453, (1.544, 56)),
    (14.574, 1.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 3.009, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.16306, -2.8449e-03, 9.3771e-04, -1.2018e-03, 5.9818e-04, -1.6594e-04, 2.2056e-05, -1.0417e-06),
    3: (-6.5048, 8.4413e-03, 5.9927e-03, -1.5029e-02, 1.3054e-02, -6.1286e-03, 1.4452e-03, -1.3273e-04),
    4: (-0.6018, 3.0556e-02, -8.8341e-04, -1.1851e-02, 1.2065e-02, -6.0838e-03, 1.5131e-03, -1.4556e-04),
    5: (8.7117, 2.1891e-02, -2.2684e-02, 2.3768e-02, -1.2916e-02, 2.7325e-03, 1.5054e-05, -4.7047e-05),
    6: (67.506, 1.7188e-03, -3.1438e-02, 5.5686e-02, -4.1674e-02, 1.5667e-02, -2.9405e-03, 2.3015e-04),
    7: (20.606, -1.8644e-02, -3.1776e-03, 3.3492e-02, -4.8637e-02, 3.0723e-02, -8.9863e-03, 1.0013e-03),
    8: (-3.0486, -8.9955e-03, 1.9886e-03, 1.3768e-02, -3.3363e-02, 2.3668e-02, -6.7585e-03, 6.575e-04),
    9: (-2.7097, -1.8292e-02, 2.1453e-02, -2.7654e-02, 2.1517e-02, -1.3864e-02, 6.288e-03, -1.1314e-03),
    11: (67.06, -1.0171e-01, 1.8107e-03, 2.8457e-02, -3.1515e-02, 1.3982e-02, -2.1339e-03, 2.5833e-05),
    12: (-30.962, -8.0471e-02, 1.7947e-02, 3.6181e-03, -7.9403e-03, 4.237e-03, -1.0011e-03, 8.8257e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989741B1/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
