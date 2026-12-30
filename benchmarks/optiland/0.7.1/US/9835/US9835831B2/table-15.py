"""Wide-angle lens, 7 elements, 6.744 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.516714, 1.595233e-05, -4.0194e-10, -3.42e-12, -1.6e-13, 0.0, 0.0),
    2: (33.74432, 1.684952e-05, 7.31261e-09, 7.92e-11, 4.8e-13, 0.0, 0.0),
    3: (1.818263, -3.775903e-05, 1.329275e-07, 3.3862e-10, 6.25e-12, 3e-14, 0.0),
    4: (-0.6750988, -9.580167e-05, -5.194715e-06, -9.256678e-08, -1.4236e-09, -2.774e-11, 0.0),
    5: (-0.2849603, -5.6919e-05, 9.286641e-07, 6.189397e-08, 1.54363e-09, 2.586e-11, -4.3e-13),
    6: (3.933454, 0.0002051521, 1.985735e-05, 2.853734e-07, -5.527219e-08, 2.9953e-09, 9.8731e-10),
    8: (38.60484, -0.000325913, -7.98144e-06, -1.012572e-06, 9.907847e-08, 7.4246e-09, -3.5583e-10),
    9: (0.2380207, -0.0002839258, -6.140481e-06, 2.575404e-08, 1.171e-10, -7.053e-11, -3.27e-12),
    10: (-1.960669, -2.349293e-05, -2.272014e-08, 7.8753e-10, -3.042e-11, -3.8e-13, 0.0),
    11: (-2.123206, 4.885172e-05, -1.12162e-07, -3.16588e-09, -2.164e-11, -1e-14, 0.0),
    12: (-4.403179, -0.0002214845, -4.434699e-08, 5.86292e-09, 1.3189e-10, 1.42e-12, 0.0),
    13: (33.56474, -0.0001475931, -1.930089e-06, -1.477393e-08, -8.832e-11, 4.38e-12, 6e-14),
    14: (2.1751, 9.883455e-05, 2.233778e-07, 9.0151e-10, 6.273e-11, -1.6e-13, 7e-14),
    15: (22.96751, 0.0001851032, 7.070317e-07, -1.216596e-08, 1.8443e-10, -6.78e-12, 2.5e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (38.41549872, 3.083, 1.65),  # 1
    (164.5702173, 0.051, None),
    (25.05742058, 1.828, 1.514),
    (4.484579084, 1.422, None),
    (7.747689137, 4.336, 1.65),  # 5
    (7.993162782, 1.838, None),
    (INF, 0.66, None),
    (-28.36730639, 5.531, 1.565),
    (-7.145672538, 0.116, None),
    (18.70637432, 5.689, 1.565),  # 10
    (-14.96142417, 1.411, None),
    (14.99356494, 5.269, 1.565),
    (-128.6124653, 1.108, None),
    (-15.50208128, 0.673, 1.65),
    (-73.56363056, 0.7, None),  # 15
    (INF, 0.2, 1.517),
    (INF, 1.085, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9835831B2/table-15")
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
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
