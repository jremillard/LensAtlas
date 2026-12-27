"""US10571661B2/embodiment-4: miniature camera lens, 8 elements, 3.76 mm, f/1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.76 / 1.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.402, None),  # 1: stop
    (1.834, 0.6, (1.545, 56)),
    (3.324, 0.061, None),
    (2.594, 0.2, (1.669, 19.5)),
    (1.91, 0.318, None),  # 5
    (INF, -0.173, None),
    (2.079, 0.455, (1.544, 56)),
    (6.201, 0.027, None),
    (INF, 0.306, None),
    (-184.747, 0.293, (1.669, 19.5)),  # 10
    (10.04, 0.103, None),
    (-4.3, 0.461, (1.544, 56)),
    (-1.676, 0.03, None),
    (4.442, 0.337, (1.669, 19.5)),
    (3.339, 0.395, None),  # 15
    (1.656, 0.33, (1.544, 56)),
    (1.004, 0.282, None),
    (9.927, 0.486, (1.559, 40.4)),
    (15.29, 0.25, None),
    (INF, 0.13, (1.517, 64.2)),  # 20
    (INF, 0.162, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.14994, -3.9379e-03, 7.6028e-03, -2.8921e-02, 3.1513e-02, -2.1756e-02, 4.5414e-03, 0.0, 0.0, 0.0),
    3: (-0.30847, -4.7439e-02, -7.1572e-02, 7.7995e-02, -3.5537e-02, 5.3177e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-32.415, 2.0951e-02, -1.8634e-01, 3.0281e-01, -2.1775e-01, 8.7942e-02, -1.5308e-02, 0.0, 0.0, 0.0),
    5: (-11.928, -2.094e-03, -7.6418e-02, 1.818e-01, -1.3011e-01, 3.6695e-02, 1.2825e-03, 0.0, 0.0, 0.0),
    7: (-8.6888, 4.7306e-02, -1.095e-01, 1.1636e-01, -8.9436e-02, 1.9529e-02, 7.3562e-03, 0.0, 0.0, 0.0),
    8: (11.228, -2.3296e-02, -2.3006e-02, -1.0079e-02, -1.3835e-02, 1.0141e-02, 1.726e-05, 0.0, 0.0, 0.0),
    10: (90.0, -1.8393e-01, 8.6474e-02, -2.3306e-01, 3.0473e-01, -1.4098e-01, -7.1273e-03, 1.5038e-02, -4.8914e-05, 0.0),
    11: (54.558, -3.3866e-01, 9.4505e-01, -2.0265e+00, 2.2804e+00, -1.3714e+00, 4.1304e-01, -4.8349e-02, 0.0, 0.0),
    12: (9.4628, -2.575e-01, 1.4888e+00, -3.0306e+00, 3.2054e+00, -1.8605e+00, 5.5809e-01, -6.7236e-02, -6.4327e-05, 0.0),
    13: (-1.5312, 1.5833e-01, -2.9202e-01, 3.9288e-01, -3.5333e-01, 1.8774e-01, -5.1114e-02, 5.441e-03, 0.0, 0.0),
    14: (0.82651, 2.2654e-01, -6.1992e-01, 7.3087e-01, -5.9394e-01, 3.219e-01, -1.1329e-01, 2.3358e-02, -2.0926e-03, 0.0),
    15: (-8.7226, 7.5153e-02, -1.9676e-01, 1.4801e-01, -7.0417e-02, 2.0531e-02, -3.196e-03, 2.0038e-04, 0.0, 0.0),
    16: (-8.0802, -3.7733e-01, 2.6815e-01, -2.0928e-01, 1.3966e-01, -5.9213e-02, 1.5327e-02, -2.38e-03, 2.0521e-04, -7.6115e-06),
    17: (-4.4752, -2.4447e-01, 1.818e-01, -1.1536e-01, 5.4032e-02, -1.6843e-02, 3.3677e-03, -4.16e-04, 2.9005e-05, -8.7663e-07),
    18: (-14.265, -1.1097e-02, 7.7766e-04, 1.453e-05, 3.7315e-07, -7.4913e-08, -4.586e-09, 2.5602e-10, 9.6774e-12, -2.1212e-12),
    19: (-2.3285, -3.4078e-03, -3.2668e-04, 7.4035e-06, 1.666e-06, 1.7214e-07, 1.2438e-08, -7.0867e-10, -4.5098e-11, -3.2136e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571661B2/embodiment-4")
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
