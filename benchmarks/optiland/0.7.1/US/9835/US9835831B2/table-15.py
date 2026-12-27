"""US9835831B2/table-15: miniature camera lens, 7 elements, 6.744 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6.744 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.41549872, 3.083, (1.65, 21.4)),  # 1
    (164.5702173, 0.051, None),
    (25.05742058, 1.828, (1.514, 56.8)),
    (4.484579084, 1.422, None),
    (7.747689137, 4.336, (1.65, 21.4)),  # 5
    (7.993162782, 1.838, None),
    (INF, 0.66, None),  # 7: stop
    (-28.36730639, 5.531, (1.565, 58)),
    (-7.145672538, 0.116, None),
    (18.70637432, 5.689, (1.565, 58)),  # 10
    (-14.96142417, 1.411, None),
    (14.99356494, 5.269, (1.565, 58)),
    (-128.6124653, 1.108, None),
    (-15.50208128, 0.673, (1.65, 21.4)),
    (-73.56363056, 0.7, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 1.085, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.516714, 1.595233e-05, -4.0194e-10, -3.42e-12, -1.6e-13, 0.0, 0.0),
    2: (33.74432, 1.684952e-05, 7.31261e-09, 7.92e-11, 4.8e-13, 0.0, 0.0),
    3: (1.818263, -3.775903e-05, 1.329275e-07, 3.3862e-10, 6.25e-12, 3e-14, 0.0),
    4: (-0.6750988, -9.580167e-05, -5.194715e-06, -9.256678e-08, -1.4236e-09, -2.774e-11, 0.0),
    5: (-0.2849603, -5.6919e-05, 9.286641e-07, 6.189397e-08, 1.54363e-09, 2.586e-11, -4.3e-13),
    6: (3.933454, 2.051521e-04, 1.985735e-05, 2.853734e-07, -5.527219e-08, 2.9953e-09, 9.8731e-10),
    8: (38.60484, -3.25913e-04, -7.98144e-06, -1.012572e-06, 9.907847e-08, 7.4246e-08, -3.5583e-10),
    9: (0.2380207, -2.839258e-04, -6.140481e-06, 2.575404e-08, 1.171e-10, -7.053e-11, -3.27e-12),
    10: (-1.960669, -2.349293e-05, -2.272014e-08, 7.8753e-10, -3.042e-11, -3.8e-13, 0.0),
    11: (-2.123206, 4.885172e-05, -1.12162e-07, -3.16588e-09, -2.164e-11, -1e-14, 0.0),
    12: (-4.403179, -2.214845e-04, -4.434699e-08, 5.86292e-09, 1.3189e-10, 1.42e-12, 0.0),
    13: (33.56474, -1.475931e-04, -1.930089e-06, -1.477393e-08, -8.832e-11, 4.38e-12, 6e-14),
    14: (2.1751, 9.883455e-05, 2.233778e-07, 9.0151e-10, 6.273e-11, -1.6e-13, 7e-14),
    15: (22.96751, 1.851032e-04, 7.070317e-07, -1.216596e-08, 1.8443e-10, -6.78e-12, 2.5e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835831B2/table-15")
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
