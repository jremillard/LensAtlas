"""US11106011B2/embodiment-7: miniature camera lens, 7 elements, 5.5 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.5 / 1.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.964, 0.964, (1.53, 55.8)),  # 1
    (34.869, 0.119, None),
    (-5.243, 0.238, (1.66, 20.4)),
    (-4.697, 0.248, None),
    (INF, -0.125, None),  # 5: stop
    (-10.137, 0.395, (1.53, 55.8)),
    (-7.253, 0.06, None),
    (19.704, 0.686, (1.669, 19.4)),
    (3.446, 0.493, None),
    (6.325, 0.271, (1.65, 21.5)),  # 10
    (13.538, 0.34, None),
    (-5.573, 0.58, (1.559, 40.4)),
    (5.258, 0.05, None),
    (3.992, 0.841, (1.66, 20.4)),
    (5.357, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.482, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.1766, 1.3929e-02, 1.1639e-03, 5.4402e-04, -2.5767e-04, -4.3533e-05, 0.0, 0.0),
    2: (-89.928, 7.6136e-02, -5.5889e-02, 2.0186e-02, -3.3967e-03, 2.0645e-04, 0.0, 0.0),
    3: (-3.1782, 2.4629e-01, -2.0291e-01, 9.5981e-02, -2.2192e-02, 2.0807e-03, 0.0, 0.0),
    4: (3.7454, 3.2016e-01, -2.0426e-01, 3.6314e-02, 2.8133e-02, -1.0183e-02, 0.0, 0.0),
    6: (-80.777, 1.7167e-01, -4.4762e-02, -8.3928e-02, 7.5294e-02, -1.5122e-02, -1.1672e-03, 0.0),
    7: (-37.071, 5.8358e-02, 3.2708e-03, -5.5922e-02, 4.1098e-02, -9.328e-03, 0.0, 0.0),
    8: (89.974, 7.438e-03, -6.61e-03, -4.0936e-03, -9.3649e-04, 1.3524e-03, 0.0, 0.0),
    9: (-15.442, 4.1938e-03, 6.0056e-04, -5.7399e-03, -1.3324e-03, 1.3793e-04, 0.0, 0.0),
    10: (11.569, -1.7591e-01, 2.4407e-01, -6.1906e-01, 8.1003e-01, -6.101e-01, 2.2467e-01, -2.9922e-02),
    11: (89.82, -1.9126e-01, 2.5799e-01, -5.8901e-01, 7.5729e-01, -5.4596e-01, 2.0529e-01, -3.0537e-02),
    12: (13.098, -9.3141e-02, 8.0951e-02, -1.8979e-01, 2.2552e-01, -1.1237e-01, 2.0198e-02, 0.0),
    13: (-86.99, -2.3569e-01, 2.8659e-01, -2.4173e-01, 1.1312e-01, -2.7231e-02, 2.5931e-03, 0.0),
    14: (-54.316, -2.228e-01, 2.1367e-01, -1.3855e-01, 4.06e-02, -9.2015e-04, -1.9255e-03, 2.8341e-04),
    15: (4.3372, -1.0383e-01, 4.3672e-02, -1.8423e-02, 5.2921e-03, -1.0376e-03, 1.2937e-04, -7.7096e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106011B2/embodiment-7")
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
