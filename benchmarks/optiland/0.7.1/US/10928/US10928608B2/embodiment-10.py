"""US10928608B2/embodiment-10: wide-angle lens, 6 elements, 2.93 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.93 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.22, 0.352, (1.545, 56.1)),  # 1
    (6.26, 0.11, None),
    (INF, 0.175, None),  # 3: stop
    (-4.027, 0.386, (1.544, 56)),
    (-1.551, -0.16, None),  # 5
    (INF, 0.2, None),
    (6.909, 0.2, (1.65, 21.8)),
    (2.296, 0.295, None),
    (29.107, 0.39, (1.566, 37.4)),
    (3.963, 0.224, None),  # 10
    (154.52, 1.159, (1.544, 56)),
    (-0.697, 0.04, None),
    (2.727, 0.458, (1.566, 37.4)),
    (0.577, 0.8, None),
    (INF, 0.16, (1.517, 64.2)),  # 15
    (INF, 0.171, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.3699, 1.068e-02, -2.5107e-02, 2.2576e-02, -1.2394e-01, 1.3157e-01, -4.6696e-02, 0.0, 0.0, 0.0),
    2: (16.187, -5.1442e-02, -4.7873e-02, -5.6924e-02, 1.6185e-01, -1.0355e-01, 6.3777e-03, 0.0, 0.0, 0.0),
    4: (-7.9912, -1.4306e-01, -1.0678e-02, -4.504e-01, 1.0513e+00, -1.75e+00, 7.5061e-01, 0.0, 0.0, 0.0),
    5: (-0.034429, -2.0399e-02, -3.8811e-01, 9.3094e-01, -2.0412e+00, 2.431e+00, -1.468e+00, 0.0, 0.0, 0.0),
    7: (-50.282, -1.7035e-01, -1.0909e-01, 1.8537e-02, 8.3202e-02, -4.3254e-01, 5.39e-01, -3.6221e-01, 0.0, 0.0),
    8: (-20.71, -1.7405e-02, -1.0394e-01, 4.2553e-02, 7.3998e-02, -1.3389e-01, 8.0565e-02, -1.6583e-02, 0.0, 0.0),
    9: (-90.0, -2.3934e-01, 2.3132e-01, -3.4554e-01, 4.2806e-01, -3.8485e-01, 2.0321e-01, -4.2901e-02, 0.0, 0.0),
    10: (-13.913, -2.3522e-01, 2.0619e-01, -2.0378e-01, 8.7473e-02, -9.8472e-03, -1.0235e-02, 3.9169e-03, 0.0, 0.0),
    11: (90.0, -6.858e-02, 7.4913e-02, -9.1835e-02, 1.2789e-01, -1.49e-01, 1.0615e-01, -4.2177e-02, 8.6903e-03, -7.3034e-04),
    12: (-3.992, -2.191e-01, 2.6402e-01, -2.8585e-01, 2.3644e-01, -1.3396e-01, 5.1856e-02, -1.2852e-02, 1.7921e-03, -1.0556e-04),
    13: (-0.47562, -1.8507e-01, 1.1587e-01, -7.6275e-02, 3.6468e-02, -1.1633e-02, 2.4492e-03, -3.2612e-04, 2.4757e-05, -8.1361e-07),
    14: (-3.9433, -5.5491e-02, 2.4841e-02, -1.0599e-02, 3.429e-03, -7.7039e-04, 1.1427e-04, -1.0626e-05, 5.5992e-07, -1.2731e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10928608B2/embodiment-10")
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
